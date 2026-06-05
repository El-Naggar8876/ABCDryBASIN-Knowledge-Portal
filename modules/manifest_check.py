"""
Manifest validator for ABCDryBASIN Knowledge Portal (Stage 11).

Checks partner-edited content sheet and the five data sheets for common mistakes
before they silently produce blank charts or missing text.

Public API
----------
validate_manifests(country: str) -> list[dict]
    Returns a list of issue dicts (never raises).

render_manifest_check(country: str) -> None
    Streamlit sidebar expander with the validation results.

Issue dict keys
---------------
  file        : sheet/file label (str)
  row         : 1-based row number (int)
  column      : name of the offending column (str)
  value       : the bad value found (str)
  level       : "error" | "warning"
  message     : human-readable explanation
  suggestion  : closest valid alternative, or "" if none
"""

from __future__ import annotations

import difflib
from typing import Optional

import pandas as pd

from modules import source_io

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

_VALID_PAGES      = {"home", "socioeconomic", "living_labs", "stakeholder",
                      "dissemination", "data_explorer"}
_VALID_ELEMENTS   = {"heading", "paragraph", "bullet", "caption", "section"}
_VALID_SOURCES    = {"socioeconomic", "living_labs", "stakeholder",
                      "dissemination", "sites"}
_VALID_CHART_TYPES = {"bar", "line", "stacked_bar", "pie", "scatter",
                       "box", "gauge", "table", "metric", "text"}
_VALID_DISPLAYS   = {"tab", "stack"}
_VALID_KINDS      = {"charts", "map", "swot"}

# chart types that *require* both x_field and y_field
_BIAXIAL_TYPES = {"bar", "line", "scatter", "pie"}

# Page → data source sheet (mirrors manifest._PAGE_SOURCE)
_PAGE_SOURCE = {
    "socioeconomic": "socioeconomic",
    "living_labs":   "living_labs",
    "stakeholder":   "stakeholder",
    "dissemination": "dissemination",
}


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _suggest(value: str, valid: "list[str] | set[str]") -> str:
    """Return closest match or '' if none above cutoff 0.6."""
    matches = difflib.get_close_matches(value, list(valid), n=1, cutoff=0.6)
    return matches[0] if matches else ""


def _issue(
    file: str,
    row: int,
    column: str,
    value: str,
    level: str,
    message: str,
    suggestion: str = "",
) -> dict:
    return {
        "file": file,
        "row": row,
        "column": column,
        "value": value,
        "level": level,
        "message": message,
        "suggestion": suggestion,
    }


def _read_csv_safe(path: Path) -> "tuple[Optional[pd.DataFrame], Optional[str]]":
    """Return (df, None) on success or (None, error_message) on failure."""
    if not path.exists():
        return None, None  # absent file — not an error for the validator
    try:
        df = pd.read_csv(path, dtype=str)
        df = df.fillna("")
        return df, None
    except Exception:
        pass
    # Retry with python engine and relaxed line handling (handles unquoted commas)
    try:
        df = pd.read_csv(path, dtype=str, engine="python", on_bad_lines="skip")
        df = df.fillna("")
        return df, None
    except Exception as exc:
        return None, str(exc)


# ---------------------------------------------------------------------------
# Per-source column cache  (load once per validate_manifests call)
# ---------------------------------------------------------------------------

_SOURCE_FILE = {
    "socioeconomic": "socioeconomic.csv",
    "living_labs":   "living_labs.csv",
    "stakeholder":   "stakeholder.csv",
    "dissemination": "dissemination.csv",
    "sites":         "sites.csv",
}


def _load_source_columns(country: str, source: str) -> "Optional[set[str]]":
    """Return the set of columns in a source sheet, or None if absent/empty."""
    df = source_io.load_sheet(country, source)
    if df.empty:
        return None
    return set(df.columns)


def _get_declared_sections(country: str) -> "dict[str, set[str]]":
    """Return {page: {section_key, ...}} from content sheet element=section rows."""
    df = source_io.load_sheet(country, "content")
    if df.empty:
        return {}
    result: dict = {}
    for _, row in df.iterrows():
        if str(row.get("element", "")).strip().lower() == "section":
            page = str(row.get("page", "")).strip().lower()
            # support both column name variants
            sec = str(row.get("section", row.get("section_key", ""))).strip()
            if page and sec:
                result.setdefault(page, set()).add(sec)
    return result


# ---------------------------------------------------------------------------
# content.csv validator
# ---------------------------------------------------------------------------

def _check_content(country: str) -> list[dict]:
    issues: list[dict] = []
    df = source_io.load_sheet(country, "content")
    if df.empty:
        return []  # absent or unreadable — no error

    for i, row in df.iterrows():
        row_num = int(i) + 2  # 1-based + header

        # page
        page = str(row.get("page", "")).strip().lower()
        if page and page not in _VALID_PAGES:
            issues.append(_issue(
                "content.csv", row_num, "page", page, "error",
                f"Unknown page '{page}'.",
                _suggest(page, _VALID_PAGES),
            ))

        # element
        element = str(row.get("element", "")).strip().lower()
        if element and element not in _VALID_ELEMENTS:
            issues.append(_issue(
                "content.csv", row_num, "element", element, "warning",
                f"Unknown element '{element}' — will fall back to paragraph.",
                _suggest(element, _VALID_ELEMENTS),
            ))

        # section-declaration rows: validate display and kind
        if element == "section":
            display = str(row.get("display", "")).strip().lower()
            if display and display not in _VALID_DISPLAYS:
                issues.append(_issue(
                    "content.csv", row_num, "display", display, "warning",
                    f"display='{display}' is not valid. Must be 'tab' or 'stack'.",
                    _suggest(display, _VALID_DISPLAYS),
                ))
            kind = str(row.get("kind", "")).strip().lower()
            if kind and kind not in _VALID_KINDS:
                issues.append(_issue(
                    "content.csv", row_num, "kind", kind, "warning",
                    f"kind='{kind}' is not valid. Must be 'charts', 'map', or 'swot'.",
                    _suggest(kind, _VALID_KINDS),
                ))

        # order
        order_str = str(row.get("order", "")).strip()
        if order_str:
            try:
                int(float(order_str))
            except (ValueError, TypeError):
                issues.append(_issue(
                    "content.csv", row_num, "order", order_str, "warning",
                    f"'order' value '{order_str}' is not an integer — row may sort unexpectedly.",
                ))

        # text empty
        text = str(row.get("text", "")).strip()
        if not text:
            issues.append(_issue(
                "content.csv", row_num, "text", "", "warning",
                "Empty 'text' field — this row renders nothing.",
            ))

    return issues


# ---------------------------------------------------------------------------
# layout.csv validator  (RETIRED in Stage 11 — replaced by _check_data_sheets)
# ---------------------------------------------------------------------------

def _check_layout(country: str) -> list[dict]:
    """Retained as a no-op stub so any external callers don't break."""
    return []


# ---------------------------------------------------------------------------
# Data-sheet card validator (Stage 11)
# ---------------------------------------------------------------------------

# Pages and their corresponding data source sheets
_PAGE_SOURCE = {
    "socioeconomic": "socioeconomic",
    "living_labs":   "living_labs",
    "stakeholder":   "stakeholder",
    "dissemination": "dissemination",
}


def _check_data_sheets(country: str) -> list[dict]:
    """Validate card columns on every data sheet.

    Checks per data row (when 'card' column is present):
    - section (non-blank) must match a declared section for the page
    - chart_type must be in the allowed set
    - block / position must be integers

    Checks per card group:
    - mixed chart_type across rows of the same card → warning
    - mixed block across rows of the same card → warning
    """
    issues: list[dict] = []

    declared_sections = _get_declared_sections(country)

    for page, source in _PAGE_SOURCE.items():
        df = source_io.load_sheet(country, source)
        if df.empty or "card" not in df.columns:
            continue

        file_label = f"{source} sheet"
        page_secs  = declared_sections.get(page, set())

        # Per-card aggregation for consistency checks
        card_chart_types: dict[str, list] = {}
        card_blocks:      dict[str, list] = {}

        for i, row in df.iterrows():
            row_num = int(i) + 2  # 1-based + header

            card = str(row.get("card", "") or "").strip()
            if not card:
                continue  # rows without a card value are data-only, no chart validation

            # section cross-check
            sec = str(row.get("section", "") or "").strip()
            if sec and page_secs and sec not in page_secs:
                issues.append(_issue(
                    file_label, row_num, "section", sec, "error",
                    f"section '{sec}' not declared for page '{page}' in content sheet.",
                    _suggest(sec, page_secs),
                ))

            # chart_type
            ct = str(row.get("chart_type", "") or "").strip().lower()
            if ct:
                if ct not in _VALID_CHART_TYPES:
                    issues.append(_issue(
                        file_label, row_num, "chart_type", ct, "error",
                        f"Unknown chart_type '{ct}'.",
                        _suggest(ct, _VALID_CHART_TYPES),
                    ))
                card_chart_types.setdefault(card, []).append(ct)

            # Field-picker column existence checks: series, x, y, facet, sec_y
            # Use the df already loaded above to avoid a redundant load.
            sheet_col_set = set(df.columns)
            for picker_col in ("series", "x", "y", "facet", "sec_y"):
                pick_val = str(row.get(picker_col, "") or "").strip()
                if pick_val and pick_val not in sheet_col_set:
                    issues.append(_issue(
                        file_label, row_num, picker_col, pick_val, "warning",
                        f"'{picker_col}' names column '{pick_val}' which is not "
                        f"present in the '{source}' sheet (card: '{card}').",
                        _suggest(pick_val, sheet_col_set),
                    ))

            # block / position
            for col in ("block", "position"):
                val = str(row.get(col, "") or "").strip()
                if val:
                    try:
                        int(float(val))
                    except (ValueError, TypeError):
                        issues.append(_issue(
                            file_label, row_num, col, val, "warning",
                            f"'{col}' value '{val}' is not an integer.",
                        ))

            # Accumulate block values for consistency
            blk = str(row.get("block", "") or "").strip()
            if blk:
                card_blocks.setdefault(card, []).append(blk)

        # Card-level consistency checks
        for card_name, ct_list in card_chart_types.items():
            unique_cts = list(dict.fromkeys(ct_list))  # ordered unique
            if len(unique_cts) > 1:
                issues.append(_issue(
                    file_label, 0, "chart_type", card_name, "warning",
                    f"Card '{card_name}' has mixed chart_type values "
                    f"({', '.join(unique_cts)}) — first one wins.",
                ))

        for card_name, blk_list in card_blocks.items():
            unique_blks = list(dict.fromkeys(blk_list))
            if len(unique_blks) > 1:
                issues.append(_issue(
                    file_label, 0, "block", card_name, "warning",
                    f"Card '{card_name}' has mixed block values "
                    f"({', '.join(unique_blks)}) — first one wins.",
                ))

    return issues


# ---------------------------------------------------------------------------
# Empty-section check (Stage 11 version)
# ---------------------------------------------------------------------------

def _check_empty_sections(country: str) -> list[dict]:
    """Warn when a declared section (kind=charts) has no text and no data-sheet card rows."""
    issues: list[dict] = []
    try:
        declared = _get_declared_sections(country)
        if not declared:
            return []

        content_df = source_io.load_sheet(country, "content")

        # Load kind per section from content
        sec_kinds: dict[tuple, str] = {}  # (page, section) -> kind
        if not content_df.empty:
            for _, row in content_df.iterrows():
                if str(row.get("element", "")).strip().lower() == "section":
                    pg  = str(row.get("page", "")).strip().lower()
                    sk  = str(row.get("section", row.get("section_key", ""))).strip()
                    knd = str(row.get("kind", "")).strip().lower() or "charts"
                    if pg and sk:
                        sec_kinds[(pg, sk)] = knd

        # Cache source data sheets
        _src_cache: dict[str, pd.DataFrame] = {}

        def _src(source: str) -> pd.DataFrame:
            if source not in _src_cache:
                _src_cache[source] = source_io.load_sheet(country, source)
            return _src_cache[source]

        for page, page_secs in declared.items():
            for sec_key in page_secs:
                kind = sec_kinds.get((page, sec_key), "charts")
                if kind != "charts":
                    continue  # map/swot sections handled by special_renderers

                # Any narrative text rows for this section?
                has_text = False
                if not content_df.empty:
                    narrative_elements = {"heading", "paragraph", "bullet", "caption"}
                    mask = (
                        (content_df["page"].str.strip() == page)
                        & (content_df["section"].str.strip() == sec_key)
                        & (content_df["element"].str.strip().str.lower().isin(narrative_elements))
                    )
                    has_text = mask.any()

                # Any data-sheet card rows for this section?
                has_cards = False
                source = _PAGE_SOURCE.get(page)  # type: ignore[attr-defined]
                if source:
                    src_df = _src(source)
                    if not src_df.empty and "card" in src_df.columns:
                        sec_col = src_df.get("section", pd.Series([""] * len(src_df)))
                        sec_col = sec_col.fillna("").astype(str).str.strip()
                        sec_col = sec_col.where(sec_col != "", "main")
                        card_col = src_df["card"].astype(str).str.strip()
                        has_cards = ((sec_col == sec_key) & (card_col != "")).any()

                if not has_text and not has_cards:
                    issues.append(_issue(
                        "content sheet", 0, "section", sec_key, "warning",
                        f"Section '{sec_key}' on page '{page}' is empty — "
                        f"no text lines and no card rows. "
                        f"Add rows to the content sheet or to {source or page} data sheet, "
                        f"or remove the section.",
                    ))
    except Exception:
        pass
    return issues


# ---------------------------------------------------------------------------
# Public: validate_manifests
# ---------------------------------------------------------------------------

def validate_manifests(country: str) -> list[dict]:
    """
    Validate content sheet and data sheets for *country*.

    Returns a list of issue dicts. Never raises — all exceptions are caught
    and returned as error-level issues.
    """
    issues: list[dict] = []
    try:
        issues.extend(_check_content(country))
    except Exception as exc:
        issues.append(_issue("content sheet", 0, "", "", "error",
                              f"Validator crashed on content sheet: {exc}"))
    try:
        issues.extend(_check_data_sheets(country))
    except Exception as exc:
        issues.append(_issue("data sheets", 0, "", "", "error",
                              f"Validator crashed on data sheets: {exc}"))
    try:
        issues.extend(_check_empty_sections(country))
    except Exception as exc:
        issues.append(_issue("content sheet", 0, "", "", "warning",
                              f"Empty-section check crashed: {exc}"))
    return issues


# ---------------------------------------------------------------------------
# Public: render_manifest_check  (Streamlit UI)
# ---------------------------------------------------------------------------

def render_manifest_check(country: str) -> None:
    """Render a collapsed sidebar expander with manifest validation results."""
    import streamlit as st

    issues = validate_manifests(country)

    errors   = [x for x in issues if x["level"] == "error"]
    warnings = [x for x in issues if x["level"] == "warning"]

    # Count text lines and total card rows for green summary
    n_text  = len(source_io.load_sheet(country, "content"))
    n_cards = 0
    for src in ("socioeconomic", "living_labs", "stakeholder", "dissemination"):
        src_df = source_io.load_sheet(country, src)
        if not src_df.empty and "card" in src_df.columns:
            n_cards += int((src_df["card"].astype(str).str.strip() != "").sum())

    with st.expander("🔎 Manifest check", expanded=False):
        if not issues:
            st.success(
                f"✅ Manifest looks good — {n_cards} card row(s), {n_text} text line(s)."
            )
            return

        # Summary line
        parts = []
        if errors:
            parts.append(f"{len(errors)} error{'s' if len(errors) != 1 else ''}")
        if warnings:
            parts.append(f"{len(warnings)} warning{'s' if len(warnings) != 1 else ''}")
        st.markdown(f"**{', '.join(parts)}**")

        # Group by file/sheet label
        seen_files = list(dict.fromkeys(iss["file"] for iss in issues))
        for file_name in seen_files:
            file_issues = [x for x in issues if x["file"] == file_name]
            if not file_issues:
                continue
            st.markdown(f"**{file_name}**")
            for iss in file_issues:
                icon = "❌" if iss["level"] == "error" else "⚠️"
                row_str = f"row {iss['row']} · " if iss["row"] else ""
                col_str = f"{iss['column']}: " if iss["column"] else ""
                val_str = f"'{iss['value']}' — " if iss["value"] else ""
                sug_str = f" — did you mean **{iss['suggestion']}**?" if iss["suggestion"] else ""
                st.markdown(
                    f"{icon} {row_str}{col_str}{val_str}{iss['message']}{sug_str}"
                )
