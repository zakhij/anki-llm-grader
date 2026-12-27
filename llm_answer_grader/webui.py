# Builds the HTML/CSS/JS injected into the reviewer. Everything is inlined
# (no web exports needed). State lives in window.LLMGrader, which persists
# across the question->answer flip because the reviewer swaps card content on
# the same page; each mount re-renders from that state.

from __future__ import annotations

import json
from typing import Any, Dict, Optional

# Preset accent-keyboard layouts, selectable per profile ("accent_keyboard"
# names one of these). Lowercase only; the uppercase row is derived. Each
# mirrors the letter set of the matching lexilogos.com online keyboard.
KEYBOARD_LAYOUTS = {
    "french": "àâæçéèêëîïôœùûüÿ",
}

CSS = """
#lag-root { margin-top: 1.4em; text-align: left; font-size: 15px; }
.lag-box { max-width: 620px; margin: 0 auto; padding: 12px 14px; border: 1px solid #d0d0d0;
  border-radius: 10px; background: #fafafa; }
.night_mode .lag-box { background: #2c2c30; border-color: #444; }
.lag-prev { font-size: 12.5px; color: #888; margin-bottom: 8px; }
.lag-gen { font-size: 12.5px; color: #888; margin-bottom: 8px; }
.lag-gen.failed { color: #c0392b; }
.night_mode .lag-gen.failed { color: #e77; }
.lag-genq { font-size: 18px; line-height: 1.45; margin-bottom: 10px; }
.lag-q-pending { color: #aaa; }
.lag-link { text-decoration: underline; cursor: pointer; }
.lag-textarea { width: 100%; box-sizing: border-box; min-height: 64px; resize: vertical;
  font: inherit; padding: 8px; border: 1px solid #c8c8c8; border-radius: 6px;
  background: #fff; color: inherit; }
.night_mode .lag-textarea { background: #202024; border-color: #555; }
/* Keys are <span>s, not <button>s: Anki's reviewer stylesheet restyles every
   button in the webview (pill radius, padding, margins) and would win over
   these rules. Spans render exactly as written. */
.lag-kb { margin: 8px 0 2px; }
.lag-kb-row { display: flex; flex-wrap: wrap; justify-content: center; gap: 4px;
  margin-bottom: 4px; }
.lag-key { display: inline-block; box-sizing: border-box; width: 30px; height: 30px;
  margin: 0; padding: 0; font-size: 15px; font-weight: 400; line-height: 28px;
  text-align: center; color: #c22; background: #eee; border: 1px solid #bbb;
  border-radius: 6px; box-shadow: 0 1px 1px rgba(0,0,0,.18); cursor: pointer;
  user-select: none; -webkit-user-select: none; }
.lag-key:hover { background: #fff; }
.lag-key:active { background: #ddd; box-shadow: none; transform: translateY(1px); }
.lag-key.disabled { opacity: .45; pointer-events: none; }
.lag-key-ghost { visibility: hidden; }
/* Keycaps stay light in night mode, like lexilogos' dark theme. */
.night_mode .lag-key { background: #e8e8e8; border-color: #999; color: #c22; }
.night_mode .lag-key:hover { background: #fff; }
.lag-controls { display: flex; align-items: center; gap: 10px; margin-top: 8px; }
.lag-btn { font: inherit; font-size: 14px; padding: 6px 14px; border-radius: 6px;
  border: none; background: #4a68d8; color: #fff; cursor: pointer; }
.lag-btn:disabled { opacity: .55; cursor: default; }
.lag-hint { font-size: 12px; color: #999; }
.lag-status { font-size: 13px; color: #888; }
.lag-error { margin-top: 8px; font-size: 13.5px; color: #c0392b; }
.night_mode .lag-error { color: #e77; }
.lag-feedback { margin-top: 12px; border-top: 1px solid #e0e0e0; padding-top: 10px; }
.night_mode .lag-feedback { border-top-color: #444; }
.lag-head { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }
.lag-badge { font-size: 13px; font-weight: 600; padding: 3px 10px; border-radius: 999px; color: #fff; }
.lag-badge.correct { background: #2e9e5b; }
.lag-badge.minor_issues { background: #b9a41f; }
.lag-badge.significant_errors { background: #d87e2e; }
.lag-badge.incorrect { background: #c94040; }
.lag-score { font-size: 13px; color: #777; }
.lag-suggest { font-size: 12.5px; color: #777; border: 1px solid #ccc; border-radius: 999px; padding: 2px 9px; }
.night_mode .lag-suggest { border-color: #555; color: #aaa; }
.lag-corrected { margin: 10px 0 4px; font-size: 16px; line-height: 1.5; }
.lag-corrected .lag-label, .lag-alts .lag-label, .lag-points .lag-label,
.lag-fu-answer .lag-label {
  display: block; font-size: 11px; text-transform: uppercase; letter-spacing: .07em;
  color: #999; margin-bottom: 3px; }
.lag-points ul, .lag-alts ul { margin: 4px 0 8px; padding-left: 20px; }
.lag-points li, .lag-alts li { margin: 3px 0; line-height: 1.45; }
.lag-fu { margin-top: 10px; }
.lag-fu-row { display: flex; gap: 8px; }
.lag-fu-input { flex: 1; font: inherit; font-size: 13.5px; padding: 6px 8px;
  border: 1px solid #c8c8c8; border-radius: 6px; background: #fff; color: inherit; }
.night_mode .lag-fu-input { background: #202024; border-color: #555; }
.lag-fu-btn { padding: 6px 12px; }
.lag-fu-answer { margin-bottom: 8px; font-size: 14px; line-height: 1.5; }
"""

# The persistent client. Defined once per reviewer page; mount() is called on
# every question/answer render.
JS = r"""
(function () {
  if (window.LLMGrader) return;
  // Default display labels; overridable per-mount via config
  // ("verdict_labels" / "rating_labels") for other languages or relabeled
  // answer buttons. The four rating keys mirror Anki's fixed ease values 1-4.
  var VERDICTS = {
    correct: "Correct",
    minor_issues: "Minor issues",
    significant_errors: "Needs work",
    incorrect: "Incorrect"
  };
  var RATINGS = { again: "Again", hard: "Hard", good: "Good", easy: "Easy" };

  function label(table, overrides, key) {
    return (overrides && overrides[key]) || table[key] || key;
  }

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }

  window.LLMGrader = {
    state: null,
    genTimeoutMs: 12000,  // then fall back to the card's own question

    reset: function (cardId) {
      if (this._genTimer) { clearTimeout(this._genTimer); this._genTimer = null; }
      this.state = { cardId: cardId, text: "", status: "idle",
                     feedback: null, error: null, prev: null,
                     fuQuestion: "", fuAnswer: null, fuError: null,
                     fuStatus: "idle",
                     // Generated question: none | pending | applied | skipped | failed
                     gen: null, genStatus: "none", genError: null, genNote: null,
                     qHidden: false, ownQuestion: null };
    },

    mount: function (cardId, prev, labels, keyboard, gen, side, opts) {
      if (!this.state || this.state.cardId !== cardId) this.reset(cardId);
      this.opts = opts || {};
      this.state.prev = prev;
      this.labels = labels || {};
      this.keyboard = keyboard
        ? Array.from(keyboard).filter(function (c) { return c.trim(); })
        : null;
      this.side = side || "question";
      this.syncGeneration(gen);
      this.render();
      this.applyGeneration();
      this.holdQuestion();
      this.applyAnswerKey();
    },

    // With "hide_answer_when_graded", the template's [data-llm-answer] answer
    // key is folded away once the learner has feedback (which already shows a
    // better version when needed), behind a "Show answer key" link.
    applyAnswerKey: function () {
      var s = this.state, self = this;
      if (!s || this.side !== "answer") return;
      var a = document.querySelector("[data-llm-answer]");
      if (!a) return;
      var hide = !!(this.opts.hideAnswerWhenGraded && s.feedback && !s.answerShown);
      a.style.display = hide ? "none" : "";
      var link = document.getElementById("lag-show-answer");
      if (hide && !link) {
        link = el("div", "lag-gen lag-link", "Show answer key");
        link.id = "lag-show-answer";
        link.addEventListener("click", function () {
          s.answerShown = true;
          self.applyAnswerKey();
        });
        a.parentNode.insertBefore(link, a.nextSibling);
      } else if (!hide && link) {
        link.parentNode.removeChild(link);
      }
    },

    // While a generation is pending on a template with [data-llm-question],
    // the card's own question is held back (no flash of the old one), until
    // it arrives, fails, times out, or the learner asks for the card's own.
    holdQuestion: function () {
      var s = this.state;
      if (s.genStatus !== "pending" || this.side !== "question") return;
      var q = document.querySelector("[data-llm-question]");
      if (!q) return;
      if (!q.classList.contains("lag-q-pending")) {
        s.ownQuestion = q.textContent;
        q.classList.add("lag-q-pending");
        q.textContent = "…";
      }
      if (!s.qHidden) { s.qHidden = true; this.render(); }
      var self = this, cardId = s.cardId;
      if (!this._genTimer) {
        this._genTimer = setTimeout(function () {
          self._genTimer = null;
          var st = self.state;
          if (st && st.cardId === cardId && st.genStatus === "pending") {
            self.useOwnQuestion("skipped", "That took too long — here's the card's own question.");
          }
        }, this.genTimeoutMs);
      }
    },

    useOwnQuestion: function (status, note) {
      var s = this.state;
      if (!s || s.genStatus !== "pending") return;
      s.genStatus = status;
      s.genNote = note || null;
      var q = document.querySelector("[data-llm-question].lag-q-pending");
      if (q) {
        q.classList.remove("lag-q-pending");
        if (s.ownQuestion != null) q.textContent = s.ownQuestion;
      }
      s.qHidden = false;
      this.render();
    },

    // A generated question replaces the card's own only before the learner
    // engages with it: once they type (with the card's question visible) or
    // flip, the card's question stands.
    syncGeneration: function (gen) {
      var s = this.state;
      if (s.genStatus === "applied" || s.genStatus === "skipped") return;
      if (this.side !== "question") {
        if (s.genStatus === "pending") s.genStatus = "skipped";
        return;
      }
      if (gen && gen.question) this.useGeneration(gen);
      else if (gen && gen.pending) s.genStatus = "pending";
    },

    useGeneration: function (gen) {
      var s = this.state;
      s.gen = gen;
      s.genStatus = "applied";
      if (typeof pycmd !== "undefined") {
        pycmd("llm_grader:genshown:" + JSON.stringify({ cardId: s.cardId, genId: gen.id }));
      }
    },

    showGeneration: function (data) {
      var s = this.state;
      if (!s || data.cardId !== s.cardId || !data.gen) return;
      if (s.genStatus !== "pending" && s.genStatus !== "none") return;
      if (this.side !== "question" || (!s.qHidden && (s.text || "").trim())) {
        s.genStatus = "skipped";
      } else {
        this.useGeneration(data.gen);
      }
      s.qHidden = false;
      this.render();
      this.applyGeneration();
    },

    generationFailed: function (data) {
      var s = this.state;
      if (!s || data.cardId !== s.cardId) return;
      if (s.genStatus !== "pending" && s.genStatus !== "none") return;
      s.genError = data.message;
      if (s.genStatus === "pending") {
        this.useOwnQuestion("failed");
      } else {
        s.genStatus = "failed";
        this.render();
      }
    },

    // Templates opt in by marking elements: [data-llm-question] gets the
    // generated question, [data-llm-answer] (answer side) the reference
    // answer. Without them, render() shows both inside the widget instead.
    applyGeneration: function () {
      var s = this.state;
      if (!s || s.genStatus !== "applied") return;
      var q = document.querySelector("[data-llm-question]");
      if (q) {
        q.classList.remove("lag-q-pending");
        q.textContent = s.gen.question;
      }
      if (this.side === "answer") {
        var a = document.querySelector("[data-llm-answer]");
        if (a) a.textContent = s.gen.answer || "";
      }
    },

    submit: function () {
      var s = this.state;
      if (!s) return;
      var text = (s.text || "").trim();
      if (!text || s.status === "grading") return;
      if (typeof pycmd === "undefined") return;
      s.status = "grading";
      s.error = null;
      this.render();
      pycmd("llm_grader:submit:" + JSON.stringify({ cardId: s.cardId, text: text }));
    },

    showFeedback: function (data) {
      var s = this.state;
      if (!s || data.cardId !== s.cardId) return;
      s.status = "done";
      s.feedback = data.grading;
      s.error = null;
      this.render();
      this.applyAnswerKey();
      this.unfocus();  // free the keyboard for Anki's rating shortcuts
    },

    showError: function (data) {
      var s = this.state;
      if (!s || data.cardId !== s.cardId) return;
      s.status = "idle";
      s.error = data.message;
      this.render();
      this.unfocus();
    },

    askFollowUp: function () {
      var s = this.state;
      if (!s || !s.feedback) return;
      var q = (s.fuQuestion || "").trim();
      if (!q || s.fuStatus === "asking") return;
      if (typeof pycmd === "undefined") return;
      s.fuStatus = "asking";
      s.fuAnswer = null;
      s.fuError = null;
      this.render();
      pycmd("llm_grader:followup:" + JSON.stringify({ cardId: s.cardId, question: q }));
    },

    showFollowUp: function (data) {
      var s = this.state;
      if (!s || data.cardId !== s.cardId) return;
      s.fuStatus = "idle";
      if (data.error) { s.fuError = data.error; }
      else { s.fuAnswer = data.answer; s.fuQuestion = ""; }
      this.render();
    },

    unfocus: function () {
      var root = document.getElementById("lag-root");
      var active = document.activeElement;
      if (root && active && root.contains(active)) active.blur();
    },

    // Optional accent keyboard, lexilogos-style: keycap buttons under the
    // answer box, uppercase row above the matching lowercase row. Click
    // inserts at the cursor. mousedown is suppressed so the focused input
    // keeps focus and caret while clicking keys.
    buildKeyboard: function () {
      var self = this;
      var grading = this.state.status === "grading";
      var kb = el("div", "lag-kb");

      function key(ch, ghost) {
        var cls = "lag-key" + (ghost ? " lag-key-ghost" : "")
                            + (grading ? " disabled" : "");
        var b = el("span", cls, ch);
        b.addEventListener("mousedown", function (e) { e.preventDefault(); });
        b.addEventListener("click", function () { self.insertChar(ch); });
        return b;
      }

      var upper = el("div", "lag-kb-row");
      var lower = el("div", "lag-kb-row");
      var hasUpper = false;
      this.keyboard.forEach(function (ch) {
        var up = ch.toUpperCase();
        // Caseless chars (punctuation…) get an invisible placeholder in the
        // upper row so the case pairs stay column-aligned.
        upper.appendChild(key(up, up === ch));
        if (up !== ch) hasUpper = true;
        lower.appendChild(key(ch, false));
      });
      if (hasUpper) kb.appendChild(upper);
      kb.appendChild(lower);
      return kb;
    },

    insertChar: function (ch) {
      var t = this._kbTarget;
      if (!t || t.disabled || !document.contains(t)) return;
      var start = t.selectionStart == null ? t.value.length : t.selectionStart;
      var end = t.selectionEnd == null ? start : t.selectionEnd;
      t.value = t.value.slice(0, start) + ch + t.value.slice(end);
      var pos = start + ch.length;
      t.focus();
      t.setSelectionRange(pos, pos);
      t.dispatchEvent(new Event("input"));  // sync widget state
    },

    render: function () {
      var root = document.getElementById("lag-root");
      var s = this.state;
      if (!root || !s) return;
      var self = this;
      root.innerHTML = "";
      var box = el("div", "lag-box");

      if (s.genStatus === "pending" && s.qHidden) {
        var wait = el("div", "lag-gen", "Writing a fresh question… ");
        var own = el("span", "lag-link", "use the card's own");
        own.addEventListener("click", function () { self.useOwnQuestion("skipped"); });
        wait.appendChild(own);
        box.appendChild(wait);
      } else if (s.genStatus === "pending") {
        box.appendChild(el("div", "lag-gen",
          "Writing a fresh question… (start typing to keep this one)"));
      } else if (s.genStatus === "failed") {
        box.appendChild(el("div", "lag-gen failed",
          "Couldn't generate a fresh question: " + s.genError));
      } else if (s.genStatus === "skipped" && s.genNote) {
        box.appendChild(el("div", "lag-gen", s.genNote));
      } else if (s.genStatus === "applied") {
        box.appendChild(el("div", "lag-gen", "Fresh question for this review"));
        if (!document.querySelector("[data-llm-question]")) {
          box.appendChild(el("div", "lag-genq", s.gen.question));
        }
        if (this.side === "answer" && s.gen.answer &&
            !document.querySelector("[data-llm-answer]")) {
          var ref = el("div", "lag-corrected");
          ref.appendChild(el("span", "lag-label", "Reference answer"));
          ref.appendChild(document.createTextNode(s.gen.answer));
          box.appendChild(ref);
        }
      }

      if (s.prev && !s.feedback) {
        var when = new Date(s.prev.ts * 1000).toLocaleDateString();
        box.appendChild(el("div", "lag-prev",
          "Last attempt " + when + " — " + s.prev.score + "/100 (" +
          label(VERDICTS, this.labels.verdicts, s.prev.verdict) + ")"));
      }

      var ta = el("textarea", "lag-textarea");
      ta.placeholder = "Type your answer…";
      ta.value = s.text;
      ta.disabled = s.status === "grading";
      this._kbTarget = ta;
      ta.addEventListener("focus", function () { self._kbTarget = ta; });
      ta.addEventListener("input", function () { s.text = ta.value; });
      ["keydown", "keyup", "keypress"].forEach(function (evt) {
        ta.addEventListener(evt, function (e) {
          // Keep typed keys away from Anki's reviewer shortcuts (1-4, space...)
          e.stopPropagation();
          if (evt === "keydown" && e.key === "Enter" && (e.metaKey || e.ctrlKey)) {
            e.preventDefault();
            self.submit();
          }
          if (evt === "keydown" && e.key === "Escape") ta.blur();
        });
      });
      box.appendChild(ta);

      if (this.keyboard && this.keyboard.length) {
        box.appendChild(this.buildKeyboard());
      }

      var controls = el("div", "lag-controls");
      var btn = el("button", "lag-btn",
        s.status === "grading" ? "Grading…" : "Grade with Claude");
      btn.disabled = s.status === "grading";
      btn.addEventListener("click", function () { self.submit(); });
      controls.appendChild(btn);
      if (s.status === "grading") {
        controls.appendChild(el("span", "lag-status", "asking Claude…"));
      } else {
        controls.appendChild(el("span", "lag-hint", "⌘/Ctrl+Enter to submit"));
      }
      box.appendChild(controls);

      if (s.error) box.appendChild(el("div", "lag-error", s.error));
      if (s.feedback) {
        box.appendChild(this.buildFeedback(s.feedback));
        box.appendChild(this.buildFollowUp());
      }

      root.appendChild(box);
    },

    buildFollowUp: function () {
      var s = this.state;
      var self = this;
      var wrap = el("div", "lag-fu");

      if (s.fuAnswer) {
        var ans = el("div", "lag-fu-answer");
        ans.appendChild(el("span", "lag-label", "Answer"));
        ans.appendChild(document.createTextNode(s.fuAnswer));
        wrap.appendChild(ans);
      }
      if (s.fuError) wrap.appendChild(el("div", "lag-error", s.fuError));

      var row = el("div", "lag-fu-row");
      var input = el("input", "lag-fu-input");
      input.type = "text";
      input.placeholder = "Ask about this grading… (e.g. why is that wrong?)";
      input.value = s.fuQuestion;
      input.disabled = s.fuStatus === "asking";
      input.addEventListener("focus", function () { self._kbTarget = input; });
      input.addEventListener("input", function () { s.fuQuestion = input.value; });
      ["keydown", "keyup", "keypress"].forEach(function (evt) {
        input.addEventListener(evt, function (e) {
          e.stopPropagation();
          if (evt === "keydown" && e.key === "Enter") {
            e.preventDefault();
            self.askFollowUp();
          }
          if (evt === "keydown" && e.key === "Escape") input.blur();
        });
      });
      row.appendChild(input);
      var btn = el("button", "lag-btn lag-fu-btn",
        s.fuStatus === "asking" ? "…" : "Ask");
      btn.disabled = s.fuStatus === "asking";
      btn.addEventListener("click", function () { self.askFollowUp(); });
      row.appendChild(btn);
      wrap.appendChild(row);
      return wrap;
    },

    buildFeedback: function (g) {
      var panel = el("div", "lag-feedback");
      var head = el("div", "lag-head");
      head.appendChild(el("span", "lag-badge " + g.verdict,
        label(VERDICTS, this.labels.verdicts, g.verdict)));
      head.appendChild(el("span", "lag-score", g.score + "/100"));
      head.appendChild(el("span", "lag-suggest",
        (this.labels.suggested_prefix || "Suggested: ") +
        label(RATINGS, this.labels.ratings, g.suggested_rating)));
      panel.appendChild(head);

      if (g.corrected_version) {
        var corr = el("div", "lag-corrected");
        corr.appendChild(el("span", "lag-label", "Better version"));
        corr.appendChild(document.createTextNode(g.corrected_version));
        panel.appendChild(corr);
      }
      if (g.feedback && g.feedback.length) {
        var pts = el("div", "lag-points");
        pts.appendChild(el("span", "lag-label", "Feedback"));
        var ul = el("ul");
        g.feedback.forEach(function (p) { ul.appendChild(el("li", null, p)); });
        pts.appendChild(ul);
        panel.appendChild(pts);
      }
      if (g.alternatives && g.alternatives.length) {
        var alts = el("div", "lag-alts");
        alts.appendChild(el("span", "lag-label", "Also acceptable"));
        var ul2 = el("ul");
        g.alternatives.forEach(function (a) { ul2.appendChild(el("li", null, a)); });
        alts.appendChild(ul2);
        panel.appendChild(alts);
      }
      return panel;
    }
  };
})();
"""


def _js_json(obj: Any) -> str:
    # </script>-safe JSON literal for embedding in inline <script>
    return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")


def widget_html(
    card_id: int,
    prev_entry: Optional[Dict[str, Any]],
    labels: Optional[Dict[str, Any]] = None,
    keyboard: Optional[str] = None,
    gen: Optional[Dict[str, Any]] = None,
    side: str = "question",
    opts: Optional[Dict[str, Any]] = None,
) -> str:
    prev = None
    if prev_entry:
        prev = {
            "ts": prev_entry.get("ts"),
            "score": prev_entry.get("score"),
            "verdict": prev_entry.get("verdict"),
        }
    return (
        f"<style id='lag-style'>{CSS}</style>"
        "<div id='lag-root'></div>"
        f"<script>{JS}\nLLMGrader.mount({_js_json(card_id)}, {_js_json(prev)}, "
        f"{_js_json(labels or {})}, {_js_json(keyboard)}, {_js_json(gen)}, "
        f"{_js_json(side)}, {_js_json(opts or {})});</script>"
    )
