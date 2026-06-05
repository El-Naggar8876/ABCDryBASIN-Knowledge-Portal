"""Manifest loader for ABCDryBASIN Knowledge Portal (Stage 11).

Partners control text, sections/tabs, and chart types by editing the data
sheets themselves (socioeconomic, living_labs, stakeholder, dissemination).
Five columns appended to every data sheet drive chart layout:

  section    - which tab/section the row belongs to
  card       - chart group name (card heading); rows sharing a name form one chart
  chart_type - bar | line | stacked_bar | pie | scatter | box | gauge | table | metric | text
  block      - integer; same block -> side-by-side; different block -> stacked
  position   - integer; left-to-right order within a block
  x          - column to use as the x-axis (falls back to source default)
  y          - column to use as the primary y-axis height (falls back to source default)
  series     - column that splits the chart into legend colours
  facet      - column that splits the chart into side-by-side panels
  sec_y      - optional second measure drawn as a dotted line on a right-hand axis

The standalone ``layout`` sheet is retired (kept as a thin back-compat stub).

Public API
----------
get_content(country)                             -> pd.DataFrame
get_sections(country, page)                      -> list[dict]
render_text(country, page, section=None)         -> None
render_page_layout(country, page, section=None)  -> None
render_page(country, page, special_renderers={}) -> None
"""

from __future__ import annotations

from itertools import groupby
from typing import Optional

import pandas as pd
import streamlit as st

from modules import source_io

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

_CONTENT_COLS = ["page", "section", "element", "order", "text", "display", "kind"]

# Which data sheet feeds a page's chart cards
_PAGE_SOURCE: dict[str, str] = {
    "socioeconomic": "socioeconomic",
    "living_labs":   "living_labs",
    "stakeholder":   "stakeholder",
    "dissemination": "dissemination",
}

# (label_field, value_field) used to plot each source's rows.
# value_field=None → table/list render (no numeric axis).
_SOURCE_FIELDS: dict[str, tuple] = {
    "socioeconomic": ("indicator_name", "value"),
    "living_labs":   ("indicator_name", "value"),
    "stakeholder":   ("label",          "value"),
    "dissemination": ("title",          None),
}

# Columns that carry figure-control metadata (never data)
_CONTROL_COLS = [
    "card", "section", "chart_type", "x", "y",
    "series", "facet", "sec_y", "block", "position", "filter",
]


def _apply_row_filter(df: "pd.DataFrame", expr) -> "pd.DataFrame":
    """Filter *df* by a simple ``filter`` expression from a definition row.

    Grammar: conditions separated by ``;`` (AND). Each condition is
    ``col=value`` or ``col!=value``; ``value`` may list alternatives with ``|``
    (OR). Whitespace is ignored. Unknown columns / blank expr → no filtering.
    """
    if expr is None or str(expr).strip() == "":
        return df
    out = df
    for cond in str(expr).split(";"):
        cond = cond.strip()
        if not cond:
            continue
        neg = "!=" in cond
        sep = "!=" if neg else "="
        if sep not in cond:
            continue
        col, val = cond.split(sep, 1)
        col = col.strip()
        if col not in out.columns:
            continue
        vals = [v.strip() for v in val.split("|")]
        s = out[col].astype(str).str.strip()
        mask = s.isin(vals)
        out = out[~mask] if neg else out[mask]
    return out


def _split_definitions(rows: "pd.DataFrame"):
    """Split a sheet into (definition_rows, data_pool).

    A *definition* row has a non-empty ``card`` and **no** data in any
    non-control column.  When at least one definition row exists, the remaining
    rows form the shared data pool every figure is plotted against.  When no
    definition rows exist, returns (empty_df, rows) so callers fall back to the
    legacy per-row behaviour.
    """
    if "card" not in rows.columns:
        return rows.iloc[0:0].copy(), rows
    data_cols = [c for c in rows.columns if c not in _CONTROL_COLS]
    card_nonblank = rows["card"].astype(str).str.strip() != ""
    if data_cols:
        data_blank = (
            rows[data_cols]
            .astype(str)
            .apply(lambda s: s.str.strip())
            .eq("")
            .all(axis=1)
        )
    else:
        data_blank = card_nonblank  # degenerate: no data cols at all
    def_mask = card_nonblank & data_blank
    return rows[def_mask].copy(), rows[~def_mask].copy()


# ---------------------------------------------------------------------------
# Manifest loaders
# ---------------------------------------------------------------------------

def get_content(country: str) -> pd.DataFrame:
    """Load content sheet for *country* (workbook → CSV → empty)."""
    df = source_io.load_sheet(country, "content")
    if df.empty:
        return pd.DataFrame(columns=_CONTENT_COLS)
    # Back-compat: old column name section_key → section
    if "section_key" in df.columns and "section" not in df.columns:
        df = df.rename(columns={"section_key": "section"})
    # Ensure all expected columns are present
    for c in _CONTENT_COLS:
        if c not in df.columns:
            df[c] = ""
    return df[_CONTENT_COLS]


def get_layout(country: str) -> pd.DataFrame:
    """Back-compat stub — returns an empty DataFrame. Layout is now driven by data sheets."""
    return pd.DataFrame()


def get_sections(country: str, page: str) -> list[dict]:
    """Ordered list of sections declared for *page* in content.csv.

    Each entry:
      {"section": str, "title": str, "display": "tab"|"stack",
       "kind": "charts"|"map"|"swot", "order": int}

    Falls back to a single implicit main section (``_fallback=True``) when the
    page has no  element=section  rows — preserves today's behaviour for
    countries/pages that have not yet added section declarations.
    """
    _FALLBACK: list[dict] = [
        {"section": "main", "title": "", "display": "tab",
         "kind": "charts", "order": 1, "_fallback": True}
    ]
    content = get_content(country)
    if content.empty:
        return _FALLBACK
    page_rows = content[content["page"].str.strip() == page]
    if page_rows.empty:
        return _FALLBACK
    sec_mask = page_rows["element"].str.strip().str.lower() == "section"
    sec_rows = page_rows[sec_mask]
    if sec_rows.empty:
        return _FALLBACK
    result: list[dict] = []
    for _, row in sec_rows.iterrows():
        sec_key = str(row.get("section", "")).strip()
        if not sec_key:
            continue
        title   = str(row.get("text",    "")).strip() or sec_key
        display = str(row.get("display", "")).strip().lower() or "tab"
        kind    = str(row.get("kind",    "")).strip().lower() or "charts"
        try:
            order = int(float(str(row.get("order", 999))))
        except (ValueError, TypeError):
            order = 999
        result.append({"section": sec_key, "title": title,
                        "display": display, "kind": kind, "order": order})
    if not result:
        return _FALLBACK
    result.sort(key=lambda x: x["order"])
    return result


# ---------------------------------------------------------------------------
# Text renderer
# ---------------------------------------------------------------------------

def render_text(
    country: str,
    page: str,
    section: Optional[str] = None,
) -> None:
    """Render content.csv rows for *page*, sorted by order.

    When *section* is given, only render rows whose ``section`` value matches.
    When *section* is None, render all non-section rows for the page (back-compat).

    element → rendering
    heading   →  st.markdown("## <text>")
    paragraph →  st.markdown("<text>")
    bullet    →  st.markdown("- <text>")
    caption   →  st.caption("<text>")
    """
    content = get_content(country)
    if content.empty:
        return
    page_rows = content[content["page"].str.strip() == page].copy()
    if page_rows.empty:
        return
    # Never render section-declaration rows as text
    page_rows = page_rows[
        page_rows["element"].str.strip().str.lower() != "section"
    ]
    if section is not None:
        page_rows = page_rows[page_rows["section"].str.strip() == section]
    if page_rows.empty:
        return
    page_rows["_order"] = pd.to_numeric(page_rows["order"], errors="coerce").fillna(999)
    page_rows = page_rows.sort_values("_order")

    for _, row in page_rows.iterrows():
        element = str(row.get("element", "paragraph")).strip().lower()
        text    = str(row.get("text",    "")).strip()
        if not text:
            continue
        if element == "heading":
            st.markdown(f"## {text}")
        elif element == "bullet":
            st.markdown(f"- {text}")
        elif element == "caption":
            st.caption(text)
        else:  # paragraph (default)
            st.markdown(text)


# ---------------------------------------------------------------------------
# Layout / chart renderer (Stage 11 — driven by data-sheet card columns)
# ---------------------------------------------------------------------------

def render_page_layout(
    country: str,
    page: str,
    *,
    section: Optional[str] = None,
    data_dfs: Optional[dict[str, pd.DataFrame]] = None,  # kept for back-compat; unused
) -> None:
    """Render chart cards for *page* built from the page's data sheet.

    Each data row that carries a non-empty ``card`` value belongs to a chart
    group with that name.  Card-level attributes (``chart_type``, ``block``,
    ``position``) are taken from the **first row** of each card group.

    Cards in the same ``block`` are placed side-by-side (st.columns).
    Cards in different blocks stack vertically.

    When *section* is given only rows whose ``section`` value matches are
    rendered (blank section → treated as ``main``).
    """
    from modules.visualizations import render_manifest_chart

    source = _PAGE_SOURCE.get(page)
    if not source:
        return

    df = source_io.load_sheet(country, source)
    if df.empty or "card" not in df.columns:
        return

    rows = df.copy()
    defs, pool = _split_definitions(rows)

    if not defs.empty:
        # ── Definition mode: one row per figure, plotted over the shared pool ──
        defs["card"] = defs["card"].astype(str).str.strip()
        if "section" in defs.columns:
            defs["section"] = defs["section"].fillna("").astype(str).str.strip()
            defs["section"] = defs["section"].where(defs["section"] != "", "main")
        else:
            defs["section"] = "main"
        if section is not None:
            defs = defs[defs["section"] == section]
        if defs.empty or pool.empty:
            return

        # Data-only pool (control columns are blank on data rows; drop them so
        # table figures don't show empty control columns).
        pool_data = pool.drop(
            columns=[c for c in _CONTROL_COLS if c in pool.columns],
            errors="ignore",
        )

        for col in ("block", "position"):
            if col in defs.columns:
                defs[col] = pd.to_numeric(defs[col], errors="coerce").fillna(1).astype(int)
            else:
                defs[col] = 1

        ordered = sorted(
            defs.to_dict("records"),
            key=lambda d: (int(d["block"]), int(d["position"])),
        )

        label_field, value_field = _SOURCE_FIELDS.get(source, ("indicator_name", "value"))

        for block_id, block_iter in groupby(ordered, key=lambda d: int(d["block"])):
            block_defs = list(block_iter)
            n = len(block_defs)
            cols = st.columns(n) if n > 1 else [st]  # type: ignore[list-item]
            for col_ctx, d in zip(cols, block_defs):
                card_name = str(d["card"])

                def _pick(key: str, _d: dict = d) -> Optional[str]:
                    v = str(_d.get(key, "") or "").strip()
                    return v or None

                chart_type = (_pick("chart_type") or "bar").lower()
                if value_field is None:
                    chart_type = "table"
                series_field = _pick("series")
                card_x       = _pick("x")
                card_y       = _pick("y")
                card_facet   = _pick("facet")
                card_sec_y   = _pick("sec_y")

                eff_x: Optional[str] = card_x if (card_x and card_x in pool_data.columns) else label_field
                eff_y: Optional[str] = card_y if (card_y and card_y in pool_data.columns) else value_field
                facet_field: Optional[str] = card_facet if (card_facet and card_facet in pool_data.columns) else None
                sec_y_field: Optional[str] = card_sec_y if (card_sec_y and card_sec_y in pool_data.columns) else None

                fdf = _apply_row_filter(pool_data, d.get("filter"))
                if fdf.empty:
                    fdf = pool_data  # nothing matched — show the whole pool rather than nothing
                # Drop columns that are entirely blank in this slice, so table
                # figures show only the relevant fields (no empty columns).
                _nonblank = fdf.astype(str).apply(lambda s: s.str.strip()).ne("").any()
                _keep = [c for c in fdf.columns if _nonblank.get(c, True)]
                if _keep:
                    fdf = fdf[_keep]

                sec_label   = section or "main"
                section_key = f"{page}_{sec_label}_{card_name}"

                with (col_ctx if n > 1 else _NullContext()):
                    render_manifest_chart(
                        df=fdf.copy(),
                        chart_type=chart_type,
                        x_field=eff_x,
                        y_field=eff_y,
                        title=card_name,
                        section_key=section_key,
                        country=country,
                        series_field=series_field,
                        facet_field=facet_field,
                        sec_y_field=sec_y_field,
                    )
        return

    # ── Legacy mode (unchanged): controls live on the data rows ───────────────

    # Forward-fill card (and section) so partners can fill the control columns
    # on only the FIRST row of each card; blank continuation rows attach to the
    # card above. A no-op when every row is already filled.
    def _ffill_blank(col: str) -> None:
        if col in rows.columns:
            rows[col] = (
                rows[col].astype("string").str.strip()
                .replace("", pd.NA).ffill()
            )
    _ffill_blank("card")
    _ffill_blank("section")

    # Normalise section column
    if "section" in rows.columns:
        rows["section"] = rows["section"].fillna("").astype(str).str.strip()
    else:
        rows["section"] = ""
    rows["section"] = rows["section"].where(rows["section"] != "", "main")

    if section is not None:
        rows = rows[rows["section"] == section]

    rows["card"] = rows["card"].astype(str).str.strip()
    rows = rows[rows["card"] != ""]
    if rows.empty:
        return

    # Coerce block / position
    for col in ("block", "position"):
        if col in rows.columns:
            rows[col] = pd.to_numeric(rows[col], errors="coerce").fillna(1).astype(int)
        else:
            rows[col] = 1

    label_field, value_field = _SOURCE_FIELDS.get(source, ("indicator_name", "value"))

    # Build ordered, de-duplicated card list sorted by (block, position, first_seen_index)
    seen: dict[str, dict] = {}  # card_name -> {block, position, idx}
    for idx, row in rows.iterrows():
        name = str(row["card"])
        if name not in seen:
            seen[name] = {
                "block":    int(row["block"]),
                "position": int(row["position"]),
                "idx":      idx,
            }

    ordered_cards = sorted(seen.items(), key=lambda kv: (
        kv[1]["block"], kv[1]["position"], kv[1]["idx"]
    ))

    # Group by block for st.columns layout
    for block_id, block_iter in groupby(ordered_cards, key=lambda kv: kv[1]["block"]):
        block_cards = list(block_iter)
        n = len(block_cards)
        cols = st.columns(n) if n > 1 else [st]  # type: ignore[list-item]

        for col_ctx, (card_name, card_meta) in zip(cols, block_cards):
            card_rows = rows[rows["card"] == card_name].copy()
            if card_rows.empty:
                continue

            # chart_type: first non-empty value in the card's rows
            chart_type = "bar"
            if "chart_type" in card_rows.columns:
                non_empty = card_rows["chart_type"].astype(str).str.strip().replace("", pd.NA).dropna()
                if not non_empty.empty:
                    chart_type = non_empty.iloc[0].lower()

            # For dissemination (value_field is None) force table render
            if value_field is None:
                chart_type = "table"

            # Helper: first non-empty string in a card column (or None)
            def _first_nonempty(col_name: str) -> Optional[str]:
                if col_name not in card_rows.columns:
                    return None
                _vals = (
                    card_rows[col_name]
                    .astype(str).str.strip()
                    .replace("", pd.NA).dropna()
                )
                return str(_vals.iloc[0]) if not _vals.empty else None

            # series: first non-empty value in the card's rows
            series_field: Optional[str] = _first_nonempty("series")

            # x, y, facet, sec_y: field-picker columns (first non-blank cell in the card)
            card_x     = _first_nonempty("x")
            card_y     = _first_nonempty("y")
            card_facet = _first_nonempty("facet")
            card_sec_y = _first_nonempty("sec_y")

            # Resolve effective fields (card pick wins over source default)
            eff_x: Optional[str] = (
                card_x if (card_x and card_x in card_rows.columns) else label_field
            )
            eff_y: Optional[str] = (
                card_y if (card_y and card_y in card_rows.columns) else value_field
            )
            facet_field: Optional[str] = (
                card_facet if (card_facet and card_facet in card_rows.columns) else None
            )
            sec_y_field: Optional[str] = (
                card_sec_y if (card_sec_y and card_sec_y in card_rows.columns) else None
            )

            sec_label = section or "main"
            section_key = f"{page}_{sec_label}_{card_name}"

            with (col_ctx if n > 1 else _NullContext()):
                render_manifest_chart(
                    df=card_rows,
                    chart_type=chart_type,
                    x_field=eff_x,
                    y_field=eff_y,
                    title=card_name,
                    section_key=section_key,
                    country=country,
                    series_field=series_field,
                    facet_field=facet_field,
                    sec_y_field=sec_y_field,
                )


# ---------------------------------------------------------------------------
# High-level section/tab driver
# ---------------------------------------------------------------------------

def render_page(
    country: str,
    page: str,
    *,
    special_renderers: Optional[dict] = None,
) -> None:
    """Render a page as partner-controlled tabs / stacked blocks.

    1. ``get_sections`` returns the ordered section list from content.csv.
    2. Sections with ``display != 'stack'`` become ``st.tabs``; stack-sections
       render below the tabs as plain blocks.
    3. Each section is dispatched:

       - Section-key renderer (``special_renderers[section_key]``) — highest priority.
       - Kind renderer (``special_renderers[kind]``) — e.g. 'map', 'swot'.
       - ``kind='map'`` with no renderer → caption.
       - Otherwise: ``render_text`` + ``render_page_layout`` for this section;
         if both empty, show awaiting-upload notice.

    ``special_renderers`` callables receive ``(country: str)`` as the sole arg.
    Keys can be section-key strings *or* kind strings; section-key takes priority.
    """
    from modules import data_loader as dl

    if special_renderers is None:
        special_renderers = {}

    sections = get_sections(country, page)
    tab_secs   = [s for s in sections if s.get("display", "tab") != "stack"]
    stack_secs = [s for s in sections if s.get("display", "tab") == "stack"]

    def _charts(sec_key: str, is_fallback: bool, quiet: bool = False) -> None:
        """Render text + chart cards for one section."""
        filter_sec = None if is_fallback else sec_key
        render_text(country, page, section=filter_sec)

        # Check for card rows in the data sheet
        has_cards = False
        source = _PAGE_SOURCE.get(page)
        if source:
            src_df = source_io.load_sheet(country, source)
            if not src_df.empty and "card" in src_df.columns:
                if is_fallback:
                    card_vals = src_df["card"].astype(str).str.strip()
                    has_cards = (card_vals != "").any()
                else:
                    defs_df, pool_df = _split_definitions(src_df)
                    if not defs_df.empty:
                        sec = (
                            defs_df.get("section", pd.Series([""] * len(defs_df)))
                            .astype("string").str.strip()
                        )
                        sec = sec.where(sec.fillna("") != "", "main").fillna("main")
                        has_cards = (sec == sec_key).any()
                    else:
                        sec_col = (
                            src_df.get("section", pd.Series([""] * len(src_df)))
                            .astype("string").str.strip().replace("", pd.NA).ffill()
                        )
                        card_col = (
                            src_df["card"].astype("string").str.strip()
                            .replace("", pd.NA).ffill()
                        )
                        sec_col = sec_col.fillna("main")
                        card_col = card_col.fillna("")
                        has_cards = ((sec_col == sec_key) & (card_col != "")).any()

        if has_cards:
            render_page_layout(country, page, section=filter_sec)

        # Check for narrative text rows
        has_text = False
        content  = get_content(country)
        if not content.empty:
            pgc = content[content["page"].str.strip() == page]
            if not is_fallback:
                pgc = pgc[pgc["section"].str.strip() == sec_key]
            narrative = pgc[
                pgc["element"].str.strip().str.lower().isin(
                    {"heading", "paragraph", "bullet", "caption"}
                )
            ]
            has_text = not narrative.empty

        if not has_cards and not has_text and not quiet:
            dl.awaiting_upload_notice(country, f"{source or 'data'} sheet / content")

    def _render_one(sec: dict) -> None:
        sec_key     = sec["section"]
        kind        = sec.get("kind", "charts")
        is_fallback = sec.get("_fallback", False)
        # Section-key renderer takes highest priority, then kind renderer
        fn = special_renderers.get(sec_key) or special_renderers.get(kind)
        if fn is not None:
            fn(country)
            # Layer any figures / narrative text defined for THIS section
            # beneath the special renderer (quiet: no "awaiting" notice if none).
            _charts(sec_key, is_fallback, quiet=True)
            return
        if kind == "map":
            st.caption("_No map renderer registered for this section._")
            _charts(sec_key, is_fallback, quiet=True)
            return
        # 'charts', 'swot' (fallback to charts), unknown → charts
        _charts(sec_key, is_fallback)

    if tab_secs:
        labels = [s["title"] or s["section"] for s in tab_secs]
        tabs = st.tabs(labels)
        for tab, sec in zip(tabs, tab_secs):
            with tab:
                _render_one(sec)

    for sec in stack_secs:
        if sec.get("title"):
            st.subheader(sec["title"])
        _render_one(sec)


# ---------------------------------------------------------------------------
# Null context helper (used when n==1 to avoid extra indentation)
# ---------------------------------------------------------------------------

class _NullContext:
    """No-op context manager so we can use ``with col`` uniformly."""
    def __enter__(self):
        return self
    def __exit__(self, *_):
        pass
