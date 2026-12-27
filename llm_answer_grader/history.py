# Attempt/grading history, persisted as JSON in user_files/ (the directory
# Anki preserves across add-on updates). Keyed by note id. Also keeps the
# recently generated questions per note, so new ones don't repeat them.

from __future__ import annotations

import json
import os
import tempfile
import threading
import time
from typing import Any, Dict, List, Optional

MAX_ENTRIES_PER_NOTE = 50
MAX_GENERATED_PER_NOTE = 12

_lock = threading.Lock()


def _path(name: str = "history.json") -> str:
    base = os.path.join(os.path.dirname(__file__), "user_files")
    os.makedirs(base, exist_ok=True)
    return os.path.join(base, name)


def _load(name: str = "history.json") -> Dict[str, List[Any]]:
    try:
        with open(_path(name), encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def _save(data: Dict[str, List[Any]], name: str = "history.json") -> None:
    path = _path(name)
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path), suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False)
        os.replace(tmp, path)
    except OSError:
        try:
            os.unlink(tmp)
        except OSError:
            pass


def append_entry(
    note_id: int,
    attempt: str,
    grading: Dict[str, Any],
    question: Optional[str] = None,
) -> None:
    entry = {
        "ts": int(time.time()),
        "attempt": attempt,
        "verdict": grading.get("verdict"),
        "score": grading.get("score"),
        "corrected_version": grading.get("corrected_version"),
        "feedback": grading.get("feedback"),
        "suggested_rating": grading.get("suggested_rating"),
    }
    if question:
        entry["question"] = question  # the generated question that was shown
    with _lock:
        data = _load()
        entries = data.setdefault(str(note_id), [])
        entries.append(entry)
        del entries[:-MAX_ENTRIES_PER_NOTE]
        _save(data)


def last_entry(note_id: int) -> Optional[Dict[str, Any]]:
    with _lock:
        entries = _load().get(str(note_id))
    return entries[-1] if entries else None


def append_generated(note_id: int, question: str) -> None:
    with _lock:
        data = _load("generated.json")
        recent = data.setdefault(str(note_id), [])
        recent.append(question)
        del recent[:-MAX_GENERATED_PER_NOTE]
        _save(data, "generated.json")


def recent_generated(note_id: int) -> List[str]:
    with _lock:
        return list(_load("generated.json").get(str(note_id)) or [])
