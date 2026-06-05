"""
Data loader for ABCDryBASIN Knowledge Portal.

Loads partner-provided CSV data from  data/<Country>/<file>.csv.
Falls back to synthetic sample data when a file is absent, labelling it
clearly as "DEMO / placeholder" in the UI.

Public API
----------
get_socioeconomic(country)  -> (DataFrame, is_demo: bool)
get_vulnerability_df()      -> (DataFrame, any_demo: bool)
get_living_labs(country)    -> (DataFrame, is_demo: bool)
get_stakeholder(country)    -> (DataFrame, is_demo: bool)
get_dissemination(country)  -> (DataFrame, is_demo: bool)
get_sites(country)          -> (DataFrame, is_demo: bool)
get_all_socioeconomic()     -> DataFrame
get_all_living_labs()       -> DataFrame

Helpers
-------
demo_data_notice()                       – Streamlit info banner
indicator_value(df, name, default)       – extract one numeric value
swot_list(df, category)                  – SWOT text items for one quadrant
participation_value(df, label, default)  – extract a participation metric
"""

from __future__ import annotations

from pathlib import Path
from typing import Optional

import numpy as np
import pandas as pd
import streamlit as st

from modules import source_io



# ---------------------------------------------------------------------------
# Paths & constants
# ---------------------------------------------------------------------------

DATA_DIR: Path = Path(__file__).parent.parent / "data"

COUNTRIES: list[str] = [
    "Egypt", "Ethiopia", "Jordan", "Lebanon",
    "Nigeria", "Tunisia", "Yemen",
]

# Empty DataFrames with correct schema — returned when no CSV is present
_EMPTY: dict[str, pd.DataFrame] = {
    "socioeconomic": pd.DataFrame(columns=[
        "country", "pilot_site", "theme", "indicator_name", "unit", "value",
        "year", "period", "value_type", "viz_hint", "source", "notes",
    ]),
    "living_labs": pd.DataFrame(columns=[
        "country", "pilot_site", "activity", "indicator_name", "unit", "value",
        "year", "period", "value_type", "viz_hint", "source", "notes",
    ]),
    "stakeholder": pd.DataFrame(columns=[
        "country", "pilot_site", "record_type", "category", "label", "value",
        "unit", "year", "viz_hint", "source", "notes",
    ]),
    "dissemination": pd.DataFrame(columns=[
        "country", "pilot_site", "output_type", "title", "date", "url", "audience", "notes",
    ]),
    "sites": pd.DataFrame(columns=[
        "country", "site_name", "lat", "lon", "intervention_type", "status", "notes",
    ]),
}

# Minimum required columns per file type (missing columns → warning, not crash)
_REQ: dict[str, set[str]] = {
    "socioeconomic": {
        "country", "pilot_site", "theme", "indicator_name", "unit", "value", "year",
    },
    "living_labs": {
        "country", "pilot_site", "activity", "indicator_name", "unit", "value", "year",
    },
    "stakeholder": {
        "country", "pilot_site", "record_type", "category", "label",
    },
    "dissemination": {
        "country", "output_type", "title", "date",
    },
    "sites": {
        "country", "site_name", "lat", "lon", "intervention_type",
    },
}

# ---------------------------------------------------------------------------
# Internal I/O  (resolution: workbook → CSV → absent; caching in source_io)
# ---------------------------------------------------------------------------

def _load(country: str, sheet: str) -> "Optional[pd.DataFrame]":
    """
    Load one logical data sheet via source_io (workbook then CSV fallback).
    Applies numeric coercions for value / lat / lon columns.
    Emits a Streamlit warning when required columns are missing.
    Returns None when no data is available.
    """
    df = source_io.load_sheet(country, sheet)
    if df.empty:
        return None

    # Numeric coercions (source_io returns pure string dtype)
    for col in ("value", "lat", "lon"):
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    return df


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

# (Sample fallback functions removed in Stage 7 — all sections now show
#  awaiting_upload_notice() when no partner CSV is present.)


def get_socioeconomic(country: str) -> tuple[pd.DataFrame, bool]:
    """Load socioeconomic data for one country. Returns (df, is_demo)."""
    df = _load(country, "socioeconomic")
    if df is None or df.empty:
        return _EMPTY["socioeconomic"].copy(), True
    return df, False


def get_vulnerability_df() -> tuple[pd.DataFrame, bool]:
    """
    Vulnerability rows (theme='Vulnerability') for ALL countries.
    Skips countries that have no real vulnerability rows.
    Returns (df, any_demo) where any_demo=True if any country lacked data.
    """
    frames: list[pd.DataFrame] = []
    any_demo = False
    for c in COUNTRIES:
        df = _load(c, "socioeconomic")
        if df is not None and not df.empty and "theme" in df.columns:
            vuln = df[df["theme"].str.lower() == "vulnerability"].copy()
            if not vuln.empty:
                frames.append(vuln)
                continue
        any_demo = True  # no real vulnerability rows for this country

    combined = pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()
    if "value" in combined.columns:
        combined["value"] = pd.to_numeric(combined["value"], errors="coerce")
    return combined, any_demo


def get_living_labs(country: str) -> tuple[pd.DataFrame, bool]:
    """Load living_labs data for one country. Returns (df, is_demo)."""
    df = _load(country, "living_labs")
    if df is None or df.empty:
        return _EMPTY["living_labs"].copy(), True
    return df, False


def get_stakeholder(country: str) -> tuple[pd.DataFrame, bool]:
    """Load stakeholder data for one country. Returns (df, is_demo)."""
    df = _load(country, "stakeholder")
    if df is None or df.empty:
        return _EMPTY["stakeholder"].copy(), True
    return df, False


def get_dissemination(country: str) -> tuple[pd.DataFrame, bool]:
    """Load dissemination data for one country. Returns (df, is_demo)."""
    df = _load(country, "dissemination")
    if df is None or df.empty:
        return _EMPTY["dissemination"].copy(), True
    return df, False


def get_sites(country: str) -> tuple[pd.DataFrame, bool]:
    """Load sites data for one country. Returns (df, is_demo)."""
    df = _load(country, "sites")
    if df is None or df.empty:
        return _EMPTY["sites"].copy(), True
    for col in ("lat", "lon"):
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    return df, False


def get_all_socioeconomic() -> pd.DataFrame:
    """Concatenated socioeconomic data for countries that have a real CSV."""
    frames = [df for c in COUNTRIES for df, is_d in [get_socioeconomic(c)] if not is_d]
    return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()


def get_all_living_labs() -> pd.DataFrame:
    """Concatenated living_labs data for countries that have a real CSV."""
    frames = [df for c in COUNTRIES for df, is_d in [get_living_labs(c)] if not is_d]
    return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()


# ---------------------------------------------------------------------------
# UI helpers
# ---------------------------------------------------------------------------

def awaiting_upload_notice(country: str, filename: str) -> None:
    """Show a specific 'awaiting data' banner naming the exact file to add."""
    st.info(
        f"📭 **No data yet for {country}.** "
        f"Add `data/{country}/{filename}` (use the template in `data/templates/`) "
        f"and click **🔄 Refresh data** — this section will populate automatically.",
        icon="📭",
    )


def demo_data_notice(country: str = "", filename: str = "") -> None:
    """Thin alias for awaiting_upload_notice kept for backwards compatibility."""
    if country and filename:
        awaiting_upload_notice(country, filename)
    else:
        st.info(
            "📭 **No partner CSV found for this country.** "
            "Drop the relevant CSV into `data/<Country>/` and click **🔄 Refresh data**.",
            icon="📭",
        )


def has_indicator(df: pd.DataFrame, indicator_name: str) -> bool:
    """Return True if df has at least one row with the given indicator_name."""
    if df.empty or "indicator_name" not in df.columns:
        return False
    return not df[df["indicator_name"] == indicator_name].empty


def indicator_value(df: pd.DataFrame, indicator_name: str, default: float = 0.0) -> float:
    """Return the first numeric value matching indicator_name, or default."""
    if df.empty or "indicator_name" not in df.columns:
        return default
    rows = df[df["indicator_name"] == indicator_name]
    if rows.empty:
        return default
    try:
        return float(rows.iloc[0]["value"])
    except (TypeError, ValueError):
        return default


# Canonical SWOT quadrant mapping – accepts singular/plural, any capitalisation
_SWOT_CANON: dict[str, str] = {
    "strength":      "Strengths",
    "strengths":     "Strengths",
    "weakness":      "Weaknesses",
    "weaknesses":    "Weaknesses",
    "opportunity":   "Opportunities",
    "opportunities": "Opportunities",
    "threat":        "Threats",
    "threats":       "Threats",
}


def _swot_canon(value: str) -> str:
    """Normalise a SWOT category string to its canonical plural form."""
    return _SWOT_CANON.get(str(value).strip().lower(), str(value).strip())


def swot_list(df: pd.DataFrame, category: str) -> list[str]:
    """Return SWOT text items for one quadrant.

    ``category`` accepts singular or plural, any capitalisation
    (e.g. 'Strength', 'strengths', 'STRENGTHS' all match 'Strengths' rows).
    """
    if df.empty or "record_type" not in df.columns or "category" not in df.columns:
        return []
    target = _swot_canon(category)
    mask = (df["record_type"] == "swot") & (df["category"].map(_swot_canon) == target)
    return df.loc[mask, "label"].dropna().tolist()


def participation_value(df: pd.DataFrame, label: str, default: float = 0.0) -> float:
    """Return the numeric value for a participation row identified by label."""
    if df.empty or "record_type" not in df.columns or "label" not in df.columns:
        return default
    mask = (df["record_type"] == "participation") & (df["label"] == label)
    rows = df.loc[mask]
    if rows.empty:
        return default
    try:
        return float(rows.iloc[0]["value"])
    except (TypeError, ValueError):
        return default
