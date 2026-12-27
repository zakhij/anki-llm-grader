# LLM Answer Grader — inline LLM grading in the Anki reviewer.
# Injects a text input on cards matched by configured profiles; submissions
# are graded via the configured provider in a background thread and rendered
# on the card. Profiles with "generate" also get a freshly generated question
# per review, prepared a few cards ahead.

from __future__ import annotations

import json
import os
import traceback
import uuid
from typing import Any, Dict, List, Optional, Set

from aqt import gui_hooks, mw
from aqt.reviewer import Reviewer
from aqt.utils import tooltip

from . import grader, history, webui

try:
    from anki.utils import strip_html
except ImportError:  # older naming
    from anki.utils import stripHTML as strip_html  # type: ignore

PYCMD_PREFIX = "llm_grader:"

# Grading context of recently shown cards, so follow-up questions stay
# grounded in what was actually graded. {card_id: {...}}
_contexts: Dict[int, Dict[str, Any]] = {}
_MAX_CONTEXTS = 10

# Generated questions, one per card showing. A generation is consumed once
# the card is answered after the widget actually displayed it; one that never
# got shown (the learner started typing first) is kept for the next showing.
_generations: Dict[int, Dict[str, Any]] = {}  # card id -> generation
_gen_inflight: Set[int] = set()
_gen_shown: Dict[int, str] = {}  # card id -> id of the generation displayed
_MAX_GENERATIONS = 50
_MAX_INFLIGHT = 4
_PREFETCH_AHEAD = 3

_config_error_notified = False


def _run_network_task(task, on_done) -> None:
    """Run an HTTP-only task off Anki's single collection worker. Queued there,
    a slow API call would hold up Anki's own operations (answering, screen
    refreshes), whose callbacks then land on the wrong screen — e.g. a stale
    deck-overview refresh drawn over the reviewer."""
    try:
        mw.taskman.run_in_background(task, on_done, uses_collection=False)
    except TypeError:  # Anki versions before uses_collection
        mw.taskman.run_in_background(task, on_done)


def _config() -> Dict[str, Any]:
    return mw.addonManager.getConfig(__name__) or {}


def _profile_for(card) -> Optional[Dict[str, Any]]:
    name = card.note().note_type()["name"]
    return grader.match_profile(_config(), name)


def _note_config_error() -> None:
    """Log the traceback; nag at most once per session."""
    global _config_error_notified
    traceback.print_exc()
    if not _config_error_notified:
        _config_error_notified = True
        tooltip(
            "LLM Answer Grader hit an error (likely a config problem) and "
            "stayed out of the way. See Tools → LLM Answer Grader Settings.",
            period=5000,
        )


def on_card_will_show(text: str, card, kind: str) -> str:
    # Fail open, always: a broken config must never break card display.
    try:
        if kind not in ("reviewQuestion", "reviewAnswer"):
            return text
        cfg = _config()
        profile = grader.match_profile(cfg, card.note().note_type()["name"])
        if profile is None:
            return text
        prev = None
        if cfg.get("show_previous_attempt", True):
            prev = history.last_entry(card.nid)
        labels = {
            "verdicts": cfg.get("verdict_labels") or {},
            "ratings": cfg.get("rating_labels") or {},
        }
        # Per-profile layout name; a pre-v0.5 global/boolean "accent_keyboard"
        # still counts for profiles that haven't been saved with their own
        # value. Unknown names just mean no keyboard.
        kb_name = profile.get("accent_keyboard", cfg.get("accent_keyboard"))
        if kb_name is True:
            kb_name = "french"
        keyboard = None
        if isinstance(kb_name, str):
            keyboard = webui.KEYBOARD_LAYOUTS.get(kb_name.strip().lower())
        side = "answer" if kind == "reviewAnswer" else "question"
        gen = None
        if profile.get("generate"):
            if side == "question":
                _ensure_generation(card, profile)
            gen = _gen_payload(card.id)
        opts = {"hideAnswerWhenGraded": bool(profile.get("hide_answer_when_graded"))}
        return text + webui.widget_html(card.id, prev, labels, keyboard, gen, side, opts)
    except Exception:
        _note_config_error()
        return text


# --- Generated questions ----------------------------------------------------

def _gen_payload(card_id: int) -> Optional[Dict[str, Any]]:
    gen = _generations.get(card_id)
    if gen:
        return {"id": gen["id"], "question": gen["question"],
                "answer": gen.get("reference_answer", "")}
    if card_id in _gen_inflight:
        return {"pending": True}
    return None


def _ensure_generation(card, profile: Dict[str, Any]) -> None:
    """Start generating a question for this card unless one exists or is underway."""
    if card.id in _generations or card.id in _gen_inflight:
        return
    if len(_gen_inflight) >= _MAX_INFLIGHT:
        return
    note = card.note()
    fields = _note_fields(note)
    template = _template_name(card, note)
    try:
        recent = history.recent_generated(note.id)
    except Exception:
        recent = []
    cfg = _config()
    card_id = card.id
    _gen_inflight.add(card_id)

    def task() -> Dict[str, Any]:
        # Runs ahead of the learner, so one quiet retry on a network blip is
        # cheaper than losing the fresh question.
        try:
            return grader.generate(cfg, profile, fields, recent, template)
        except grader.GraderError as e:
            if not e.transient:
                raise
            return grader.generate(cfg, profile, fields, recent, template)

    def on_done(fut) -> None:
        _gen_inflight.discard(card_id)
        try:
            gen = fut.result()
        except Exception as e:  # noqa: BLE001 — the card's own content still works
            if not isinstance(e, grader.GraderError):
                traceback.print_exc()
            _eval_js("generationFailed", {"cardId": card_id, "message": str(e)})
            return
        gen["id"] = uuid.uuid4().hex[:12]
        _generations[card_id] = gen
        while len(_generations) > _MAX_GENERATIONS:
            _generations.pop(next(iter(_generations)))
        _eval_js("showGeneration", {"cardId": card_id, "gen": _gen_payload(card_id)})

    _run_network_task(task, on_done)


def _upcoming_cards(limit: int) -> List[Any]:
    try:
        queued = mw.col.sched.get_queued_cards(fetch_limit=limit)
        return [mw.col.get_card(qc.card.id) for qc in queued.cards]
    except Exception:
        return []  # older scheduler: no lookahead, generate on show only


def on_show_question(card) -> None:
    _prefetch()


def on_overview_refresh(overview) -> None:
    # The deck screen before "Study Now": warm up the first cards so the very
    # first question doesn't wait.
    _prefetch()


def _prefetch() -> None:
    """Start generations for the next few cards in the queue."""
    try:
        cfg = _config()
        if not any(p.get("generate") for p in cfg.get("profiles") or []):
            return
        for upcoming in _upcoming_cards(_PREFETCH_AHEAD + 1):
            profile = grader.match_profile(cfg, upcoming.note().note_type()["name"])
            if profile and profile.get("generate"):
                _ensure_generation(upcoming, profile)
    except Exception:
        traceback.print_exc()


def on_answer_card(reviewer, card, ease) -> None:
    shown = _gen_shown.pop(card.id, None)
    gen = _generations.get(card.id)
    if shown and gen and gen["id"] == shown:
        _generations.pop(card.id, None)


def _shown_generation(card_id: int) -> Optional[Dict[str, Any]]:
    gen = _generations.get(card_id)
    if gen and _gen_shown.get(card_id) == gen["id"]:
        return gen
    return None


def _handle_gen_shown(payload: str) -> None:
    try:
        req = json.loads(payload)
    except ValueError:
        return
    card = mw.reviewer.card
    if card is None or card.id != req.get("cardId"):
        return
    gen = _generations.get(card.id)
    if not gen or gen["id"] != req.get("genId") or _gen_shown.get(card.id) == gen["id"]:
        return
    _gen_shown[card.id] = gen["id"]
    try:
        history.append_generated(card.nid, gen["question"])
    except Exception:
        pass


def on_js_message(handled, message: str, context) -> Any:
    if not message.startswith(PYCMD_PREFIX):
        return handled
    if not isinstance(context, Reviewer):
        return handled
    try:
        _, action, payload = message.split(":", 2)
        if action == "submit":
            _handle_submit(payload)
            return (True, None)
        if action == "followup":
            _handle_followup(payload)
            return (True, None)
        if action == "genshown":
            _handle_gen_shown(payload)
            return (True, None)
    except Exception:
        _note_config_error()
        return (True, None)
    return handled


def _remember_context(card_id: int, ctx: Dict[str, Any]) -> None:
    _contexts[card_id] = ctx
    while len(_contexts) > _MAX_CONTEXTS:
        _contexts.pop(next(iter(_contexts)))


def _note_fields(note) -> Dict[str, str]:
    return {name: strip_html(note[name]).strip() for name in note.keys()}


def _template_name(card, note) -> Optional[str]:
    try:
        if len(note.note_type()["tmpls"]) > 1:
            return card.template().get("name")
    except Exception:
        pass
    return None


def _handle_submit(payload: str) -> None:
    try:
        req = json.loads(payload)
    except ValueError:
        return
    card = mw.reviewer.card
    if card is None or card.id != req.get("cardId"):
        return
    profile = _profile_for(card)
    if profile is None:
        return
    attempt = (req.get("text") or "").strip()
    if not attempt:
        return

    note = card.note()
    fields = _note_fields(note)
    template = _template_name(card, note)
    generated = _shown_generation(card.id)
    cfg = _config()
    card_id, note_id = card.id, note.id

    def task() -> Dict[str, Any]:
        return grader.grade(cfg, profile, fields, attempt, template, generated)

    def on_done(fut) -> None:
        try:
            grading = fut.result()
        except grader.GraderError as e:
            _eval_js("showError", {"cardId": card_id, "message": str(e)})
            return
        except Exception as e:  # noqa: BLE001 — never let a bug kill the UI silently
            _eval_js("showError", {"cardId": card_id, "message": f"Unexpected error: {e}"})
            return
        try:
            history.append_entry(
                note_id, attempt, grading,
                generated["question"] if generated else None,
            )
        except Exception:
            pass  # history is best-effort; never block feedback on it
        _remember_context(card_id, {
            "profile": profile, "fields": fields, "attempt": attempt,
            "grading": grading, "generated": generated,
        })
        _eval_js("showFeedback", {"cardId": card_id, "grading": grading})

    _run_network_task(task, on_done)


def _handle_followup(payload: str) -> None:
    try:
        req = json.loads(payload)
    except ValueError:
        return
    card_id = req.get("cardId")
    question = (req.get("question") or "").strip()
    ctx = _contexts.get(card_id)
    if not question or ctx is None:
        return
    cfg = _config()

    def task() -> str:
        return grader.follow_up(
            cfg, ctx["profile"], ctx["fields"], ctx["attempt"],
            ctx["grading"], question, ctx.get("generated"),
        )

    def on_done(fut) -> None:
        try:
            answer = fut.result()
        except grader.GraderError as e:
            _eval_js("showFollowUp", {"cardId": card_id, "error": str(e)})
            return
        except Exception as e:  # noqa: BLE001
            _eval_js("showFollowUp", {"cardId": card_id, "error": f"Unexpected error: {e}"})
            return
        _eval_js("showFollowUp", {"cardId": card_id, "answer": answer})

    _run_network_task(task, on_done)


def _eval_js(fn: str, obj: Dict[str, Any]) -> None:
    """Push a result into the reviewer, unless the user already moved on."""
    rev = mw.reviewer
    if rev is None or rev.card is None or rev.card.id != obj["cardId"]:
        return
    payload = json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")
    rev.web.eval(f"if (window.LLMGrader) LLMGrader.{fn}({payload});")


# --- Settings & first run ---------------------------------------------------

def _open_settings() -> None:
    try:
        from . import settings

        settings.open_dialog()
    except Exception:
        traceback.print_exc()
        tooltip("Could not open settings; use Tools → Add-ons → Config instead.")


def _first_run_marker() -> str:
    base = os.path.join(os.path.dirname(__file__), "user_files")
    os.makedirs(base, exist_ok=True)
    return os.path.join(base, "first_run_done")


def _maybe_show_first_run() -> None:
    try:
        cfg = _config()
        configured = bool(
            (cfg.get("api_key") or "").strip()
            or any(p.get("note_type_prefixes") for p in cfg.get("profiles") or [])
        )
        if configured or os.path.exists(_first_run_marker()):
            return
        with open(_first_run_marker(), "w", encoding="utf-8") as f:
            f.write("shown")
        from aqt.qt import QMessageBox

        box = QMessageBox(mw)
        box.setWindowTitle("LLM Answer Grader")
        box.setText(
            "LLM Answer Grader is installed.\n\n"
            "To get started, add your API key and point a grading profile "
            "at your note types."
        )
        open_btn = box.addButton("Open Settings…", QMessageBox.ButtonRole.AcceptRole)
        box.addButton("Later", QMessageBox.ButtonRole.RejectRole)
        box.exec()
        if box.clickedButton() is open_btn:
            _open_settings()
    except Exception:
        traceback.print_exc()


def _setup_menu() -> None:
    try:
        from aqt.qt import QAction

        action = QAction("LLM Answer Grader Settings…", mw)
        action.triggered.connect(_open_settings)
        mw.form.menuTools.addAction(action)
        # Make the add-on screen's "Config" button open the dialog too.
        mw.addonManager.setConfigAction(__name__, _open_settings)
    except Exception:
        traceback.print_exc()


gui_hooks.card_will_show.append(on_card_will_show)
gui_hooks.reviewer_did_show_question.append(on_show_question)
gui_hooks.reviewer_did_answer_card.append(on_answer_card)
if hasattr(gui_hooks, "overview_did_refresh"):
    gui_hooks.overview_did_refresh.append(on_overview_refresh)
gui_hooks.webview_did_receive_js_message.append(on_js_message)
gui_hooks.profile_did_open.append(_maybe_show_first_run)
if mw is not None:  # None when imported outside a running Anki (e.g. tests)
    _setup_menu()
