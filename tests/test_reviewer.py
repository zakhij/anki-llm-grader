# Tests for __init__.py's reviewer wiring (generation lookahead, consumption,
# grading context) with aqt stubbed out. Run: python tests/test_reviewer.py
# (needs the `anki` package for strip_html)
import json, os, sys, tempfile, types
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import anki.lang; anki.lang.set_lang("en")

class Hook(list): pass
aqt = types.ModuleType("aqt"); aqt.mw = None
aqt.gui_hooks = types.SimpleNamespace(**{n: Hook() for n in (
    "card_will_show", "webview_did_receive_js_message", "profile_did_open",
    "reviewer_did_show_question", "reviewer_did_answer_card", "overview_did_refresh")})
rev_mod = types.ModuleType("aqt.reviewer")
class Reviewer: pass
rev_mod.Reviewer = Reviewer
utils = types.ModuleType("aqt.utils"); utils.tooltip = lambda *a, **k: None
sys.modules.update({"aqt": aqt, "aqt.reviewer": rev_mod, "aqt.utils": utils})

import llm_answer_grader as L
from llm_answer_grader import history, grader
tmp = tempfile.mkdtemp()
history._path = lambda name="history.json": os.path.join(tmp, name)

class Note(dict):
    def __init__(self, nid, nt): super().__init__(Structure="S%d" % nid, Examples="a | b"); self.id = nid; self._nt = nt
    def note_type(self): return {"name": self._nt, "tmpls": [{}]}
class Card:
    def __init__(self, cid, nt="FR Structure"): self.id = cid; self.nid = cid * 10; self._note = Note(self.nid, nt)
    def note(self): return self._note
    def template(self): return {"name": "Card 1"}
cards = {i: Card(i) for i in range(1, 6)}; cards[9] = Card(9, "Other")
deferred = []
uses_collection_flags = []
class TaskMan:
    sync = True
    def run_in_background(self, task, on_done, uses_collection=True):
        uses_collection_flags.append(uses_collection)
        class F:
            def __init__(s):
                try: s.v, s.e = task(), None
                except Exception as e: s.v, s.e = None, e
            def result(s):
                if s.e: raise s.e
                return s.v
        (on_done(F()) if self.sync else deferred.append(lambda: on_done(F())))
evals = []
class Sched:
    queue = [1, 2, 3, 4]
    def get_queued_cards(self, fetch_limit):
        return types.SimpleNamespace(cards=[types.SimpleNamespace(card=types.SimpleNamespace(id=i)) for i in self.queue[:fetch_limit]])
cfg = {"profiles": [{"name": "FRS", "note_type_prefixes": ["FR Structure"], "generate": True, "hide_answer_when_graded": True,
                     "card_fields": [], "grading_instructions": "g"},
                    {"name": "Other", "note_type_prefixes": ["Other"]}]}
mw = types.SimpleNamespace(addonManager=types.SimpleNamespace(getConfig=lambda n: cfg), taskman=TaskMan(),
                           reviewer=types.SimpleNamespace(card=None, web=types.SimpleNamespace(eval=evals.append)),
                           col=types.SimpleNamespace(sched=Sched(), get_card=lambda i: cards[i]))
L.mw = mw
gen_calls, grade_calls, counter, flaky = [], [], [0], [False]
def fake_generate(cfg, profile, fields, recent, template):
    counter[0] += 1; gen_calls.append((fields["Structure"], list(recent)))
    if fields["Structure"] == "S50": raise grader.GraderError("Rate limited by the API.", transient=True)
    if fields["Structure"] == "S40" and flaky[0]: flaky[0] = False; raise grader.GraderError("Request timed out.", transient=True)
    if fields["Structure"] == "S30" and fields.get("bad"): raise grader.GraderError("Invalid API key.")
    return {"question": "Q%d-%s" % (counter[0], fields["Structure"]), "reference_answer": "A", "model": "m"}
def fake_grade(cfg, profile, fields, attempt, template, generated):
    grade_calls.append(generated)
    return {"verdict": "correct", "score": 99, "corrected_version": "", "feedback": [], "alternatives": [], "suggested_rating": "easy"}
grader.generate, grader.grade = fake_generate, fake_grade
fails = []
def ok(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ("" if cond else "  :: " + str(detail)))
    if not cond: fails.append(name)
msg = lambda action, obj: L.on_js_message(False, f"llm_grader:{action}:" + json.dumps(obj), Reviewer())

mw.reviewer.card = cards[1]
html = L.on_card_will_show("<div>card</div>", cards[1], "reviewQuestion")
g1 = L._generations[1]
ok("generated on show", g1["question"].startswith("Q1-S10"))
ok("widget carries gen + opts", json.dumps(g1["question"]) in html and '"hideAnswerWhenGraded": true' in html, html[-200:])
L.on_show_question(cards[1])
ok("lookahead generates 2,3,4 once", sorted(L._generations) == [1, 2, 3, 4] and len(gen_calls) == 4)
L.on_show_question(cards[1]); ok("no duplicates", len(gen_calls) == 4)
msg("genshown", {"cardId": 1, "genId": g1["id"]})
ok("shown recorded + persisted", L._gen_shown.get(1) == g1["id"] and history.recent_generated(10) == [g1["question"]])
msg("genshown", {"cardId": 1, "genId": g1["id"]}); msg("genshown", {"cardId": 1, "genId": "bogus"})
ok("re-render/bogus ignored", history.recent_generated(10) == [g1["question"]] and L._gen_shown.get(1) == g1["id"])
msg("submit", {"cardId": 1, "text": "Réponse"})
ok("grade gets generated", grade_calls[-1] is g1)
ok("history stores question", json.load(open(history._path()))["10"][-1].get("question") == g1["question"])
L.on_answer_card(None, cards[1], 3)
ok("answer consumes", 1 not in L._generations and 1 not in L._gen_shown)
L.on_card_will_show("x", cards[1], "reviewQuestion")
ok("next gen avoids previous", gen_calls[-1] == ("S10", [g1["question"]]))
mw.reviewer.card = cards[2]; L.on_card_will_show("x", cards[2], "reviewQuestion")
msg("submit", {"cardId": 2, "text": "x"}); ok("unshown gen not used for grading", grade_calls[-1] is None)
g2 = L._generations[2]; L.on_answer_card(None, cards[2], 3); ok("unshown gen kept", L._generations.get(2) is g2)
mw.reviewer.card = cards[5]; L.on_card_will_show("x", cards[5], "reviewQuestion")
ok("transient failure retried once", gen_calls.count(("S50", [])) == 2, gen_calls)
ok("failure reported, not cached", any("generationFailed" in e for e in evals) and 5 not in L._generations and 5 not in L._gen_inflight)
n = len(gen_calls); mw.reviewer.card = cards[9]; html9 = L.on_card_will_show("x", cards[9], "reviewQuestion")
ok("other profile: no generation, option off", len(gen_calls) == n and '"hideAnswerWhenGraded": false' in html9, html9[-120:])
mw.taskman.sync = False; L._generations.pop(3, None); mw.reviewer.card = cards[3]
ok("pending while in flight", '{"pending": true}' in L.on_card_will_show("x", cards[3], "reviewQuestion"))
deferred.pop()(); ok("delivered to current card", "showGeneration" in evals[-1] and '"cardId": 3' in evals[-1])
mw.taskman.sync = True; L._generations.clear(); n = len(gen_calls)
L.on_overview_refresh(None)
ok("deck overview prefetches", L.on_overview_refresh in aqt.gui_hooks.overview_did_refresh and sorted(L._generations) == [1, 2, 3, 4])
L._generations.clear(); flaky[0] = True; before = len(gen_calls); mw.reviewer.card = cards[4]
L.on_card_will_show("x", cards[4], "reviewQuestion")
ok("timeout then success -> generated", 4 in L._generations and len(gen_calls) == before + 2, gen_calls[before:])
cards[3]._note["bad"] = "1"; before = len(gen_calls); L.on_card_will_show("x", cards[3], "reviewQuestion")
ok("non-transient error not retried", len(gen_calls) == before + 1 and 3 not in L._generations, gen_calls[before:])
ok("all API tasks off the collection worker", uses_collection_flags and not any(uses_collection_flags), uses_collection_flags)
class OldTaskMan:  # Anki without uses_collection
    def run_in_background(self, task, on_done): on_done(types.SimpleNamespace(result=task))
mw.taskman = OldTaskMan(); L._generations.pop(4, None); mw.reviewer.card = cards[4]
L.on_card_will_show("x", cards[4], "reviewQuestion")
ok("falls back on older Anki", 4 in L._generations)
mw.taskman = TaskMan()
mw.addonManager.getConfig = lambda n: {"profiles": [{"note_type_prefixes": ["FR Structure"], "generate": True, "provider": 5}]}
ok("fail-open on bad config", L.on_card_will_show("<b>card</b>", cards[4], "reviewQuestion").startswith("<b>card</b>"))
print("test_reviewer:", "FAILED " + ", ".join(fails) if fails else "all passed")
sys.exit(1 if fails else 0)
