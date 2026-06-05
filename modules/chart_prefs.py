"""
Chart view-preference persistence.

Preferences are stored in config/view_preferences.json as:
    { "<country>|<section_key>": "<chart_type>", ... }

On load, the JSON file is read once and merged into st.session_state so every
widget in the session can read/write preferences cheaply.

If the file is not writable (e.g. read-only deployment without a writable FS),
preferences survive the current session only and a notice is shown when the
user tries to save.
"""

from __future__ import annotations

import json
from pathlib import Path

import streamlit as st

_PREFS_PATH = Path(__file__).parent.parent / "config" / "view_preferences.json"
_SESSION_KEY = "_chart_prefs"


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------

def _load_from_file() -> dict[str, str]:
    """Return the preferences dict from JSON, or {} if absent / unreadable."""
    try:
        if _PREFS_PATH.exists():
            return json.loads(_PREFS_PATH.read_text(encoding="utf-8"))
    except Exception:
        pass
    return {}


def _save_to_file(prefs: dict[str, str]) -> bool:
    """Write prefs dict to JSON. Returns True on success."""
    try:
        _PREFS_PATH.parent.mkdir(parents=True, exist_ok=True)
        _PREFS_PATH.write_text(
            json.dumps(prefs, indent=2, ensure_ascii=False), encoding="utf-8"
        )
        return True
    except Exception:
        return False


def _session_prefs() -> dict[str, str]:
    """Return (and lazily initialise) the in-session preferences dict."""
    if _SESSION_KEY not in st.session_state:
        st.session_state[_SESSION_KEY] = _load_from_file()
    return st.session_state[_SESSION_KEY]


def _pref_key(country: str, section_key: str) -> str:
    return f"{country}|{section_key}"


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def get_preference(country: str, section_key: str, default: str | None = None) -> str | None:
    """Return the saved chart type for country+section, or *default*."""
    return _session_prefs().get(_pref_key(country, section_key), default)


def set_preference(country: str, section_key: str, chart_type: str) -> bool:
    """
    Persist a chart-type preference.

    Updates the in-session dict immediately, then attempts to write
    config/view_preferences.json.  Returns True if the file was written
    successfully, False if the save was session-only.
    """
    prefs = _session_prefs()
    prefs[_pref_key(country, section_key)] = chart_type
    return _save_to_file(prefs)
