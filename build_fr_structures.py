# Builds the FR Structures deck directly into an Anki collection (Anki must
# be closed). Unlike the genanki build scripts, this uses Anki's own pylib
# (pin it to the desktop version) so it can also create the deck preset.
#
#   python build_fr_structures.py /path/to/collection.anki2
#
# One note per structure; the template shows one of 4 "English | French"
# examples at random each review (see FRONT_JS).

import html
import sys
from collections import defaultdict

from anki.collection import Collection

from fr_structures_content import CARDS

NOTE_TYPE = "FR Structure"  # grader profile matches on this prefix
DECK = "FR Structures"
PRESET = "FR Structures"
CLONE_PRESET_ID = 1776304176833  # "FR levels": ascending position, order gathered
NEW_PER_DAY = 5
FIELDS = ["Structure", "Hint", "Level", "Examples", "Notes"]
LEVELS = ["A1", "A2", "B1"]

CSS = """\
.card { font-family: arial; font-size: 20px; text-align: center; color: black; background-color: white; padding: 20px; }
.nightMode.card, .night_mode .card { color: #eee; background-color: #2f2f31; }
.frs-hint { color: #2a6db0; font-size: 16px; margin-top: 12px; }
.nightMode .frs-hint, .night_mode .frs-hint { color: #7fb3e8; }
.frs-answer { font-size: 22px; font-weight: bold; margin: 8px 0 16px; }
.frs-structure { font-size: 16px; font-weight: bold; margin-top: 12px; }
.frs-notes { font-size: 15px; color: #555; max-width: 620px; margin: 6px auto 0; line-height: 1.4; }
.nightMode .frs-notes, .night_mode .frs-notes { color: #bbb; }
"""

# Picks one example per showing, avoiding the previous pick. The front stores
# its pick in sessionStorage (window fallback) so the back shows the matching
# answer; if storage is unavailable both sides fall back to a per-day index.
FRONT_JS = r"""
<script>
window.frsRender = function () {
  var data = document.getElementById('frs-data');
  if (!data) return;
  var tmp = document.createElement('div');
  var pairs = data.innerHTML.split(/<br\s*\/?>|<\/div>|<\/p>|\n/i).map(function (s) {
    tmp.innerHTML = s;
    var t = (tmp.textContent || '').trim();
    var i = t.indexOf('|');
    return i < 0 ? null : [t.slice(0, i).trim(), t.slice(i + 1).trim()];
  }).filter(function (p) { return p && p[0]; });
  if (!pairs.length) return;

  var h = 0, src = pairs.map(function (p) { return p[0]; }).join('\n');
  for (var k = 0; k < src.length; k++) h = (h * 31 + src.charCodeAt(k)) | 0;
  var key = 'frs:' + h;
  var mem = window.frsMem = window.frsMem || {};
  var n = pairs.length;
  var daily = (Math.floor(Date.now() / 864e5) + Math.abs(h)) % n;

  function load() {
    var v = null;
    try { v = sessionStorage.getItem(key); } catch (e) {}
    if (v === null && key in mem) v = mem[key];
    v = v === null ? NaN : parseInt(v, 10);
    return v >= 0 && v < n ? v : null;
  }

  var idx;
  if (document.getElementById('frs-back')) {
    idx = load();
    if (idx === null) idx = daily;
  } else {
    var last = null;
    try { last = localStorage.getItem('frs-last:' + key); } catch (e) {}
    last = last === null ? -1 : parseInt(last, 10);
    idx = Math.floor(Math.random() * n);
    if (n > 1 && idx === last) idx = (idx + 1 + Math.floor(Math.random() * (n - 1))) % n;
    var stored = false;
    try { sessionStorage.setItem(key, String(idx)); stored = true; } catch (e) {}
    if (!stored) idx = daily;  // the back can't recover a random pick
    mem[key] = idx;
    try { localStorage.setItem('frs-last:' + key, String(idx)); } catch (e) {}
  }

  var prompt = document.getElementById('frs-prompt');
  if (prompt) prompt.textContent = pairs[idx][0];
  var answer = document.getElementById('frs-answer');
  if (answer) answer.textContent = pairs[idx][1];
};
window.frsRender();
</script>
"""

QFMT = (
    '<div id="frs-data" style="display:none">{{Examples}}</div>'
    # data-llm-* marks where the grader add-on puts a generated question/answer.
    '<div id="frs-prompt" data-llm-question></div>'
    '<div class="frs-hint">{{Hint}}</div>'
    '<br><span style="color: #888; font-size: 14px;">[{{Level}}]</span>'
    + FRONT_JS
)

AFMT = (
    '<div id="frs-back" style="display:none"></div>'
    "{{FrontSide}}"
    '<hr id="answer">'
    '<div class="frs-answer" id="frs-answer" data-llm-answer></div>'
    '<div class="frs-structure">{{Structure}}</div>'
    '<div class="frs-notes">{{Notes}}</div>'
    # On clients that run the FrontSide script before the answer div exists.
    "<script>window.frsRender && window.frsRender();</script>"
)


def ordered(cards):
    """Level bands A1 → A2 → B1; within a band, spread each section evenly
    so consecutive new cards come from different sections."""
    groups = defaultdict(list)
    for c in cards:
        groups[(c["level"], c["section"])].append(c)
    keyed = []
    for (level, _), items in groups.items():
        for i, c in enumerate(items):
            keyed.append(((LEVELS.index(level), (i + 0.5) / len(items)), c))
    keyed.sort(key=lambda kc: kc[0])
    return [c for _, c in keyed]


def examples_html(examples):
    esc = lambda s: html.escape(s, quote=False)
    return "<br>\n".join(f"{esc(en)} | {esc(fr)}" for en, fr in examples)


def build(path):
    col = Collection(path)
    try:
        mm = col.models
        if mm.by_name(NOTE_TYPE):
            sys.exit(f"note type {NOTE_TYPE!r} already exists; aborting")
        if col.decks.by_name(DECK):
            sys.exit(f"deck {DECK!r} already exists; aborting")

        m = mm.new(NOTE_TYPE)
        for name in FIELDS:
            mm.add_field(m, mm.new_field(name))
        t = mm.new_template("Card 1")
        t["qfmt"], t["afmt"] = QFMT, AFMT
        mm.add_template(m, t)
        m["css"] = CSS
        mm.add(m)
        m = mm.by_name(NOTE_TYPE)

        conf = col.decks.add_config(PRESET, clone_from=col.decks.get_config(CLONE_PRESET_ID))
        conf["new"]["perDay"] = NEW_PER_DAY
        col.decks.update_config(conf)

        did = col.decks.id(DECK)
        deck = col.decks.get(did)
        deck["conf"] = conf["id"]
        col.decks.save(deck)

        for c in ordered(CARDS):
            note = col.new_note(m)
            note["Structure"] = html.escape(c["structure"], quote=False)
            note["Hint"] = html.escape(c["hint"], quote=False)
            note["Level"] = c["level"]
            note["Examples"] = examples_html(c["examples"])
            note["Notes"] = html.escape(c["notes"], quote=False)
            note.tags = [f"FR::{c['level']}", f"FR::Structure::{c['section']}"]
            col.add_note(note, did)
        print(f"added {len(CARDS)} notes to {DECK!r} (preset id {conf['id']})")
    finally:
        col.close()


if __name__ == "__main__":
    build(sys.argv[1])
