"""
Visualization functions for creating charts and plots
"""

import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
from datetime import datetime
from typing import List, Optional


def _render_pretty_table(df) -> None:
    """Render a DataFrame as a professional, fully-styled HTML table.

    Brand header, striped rows, larger text, rounded card, and clickable links
    for URL cells. Cosmetic only; falls back to st.dataframe on any error.
    """
    import html as _html
    import streamlit as st
    try:
        cols = list(df.columns)

        def _cell(v):
            s = "" if v is None else str(v)
            sv = s.strip()
            if sv.lower().startswith(("http://", "https://")):
                safe = _html.escape(sv, quote=True)
                return (f'<a href="{safe}" target="_blank" '
                        f'style="color:#1B6CA8;text-decoration:none;font-weight:600;">'
                        f'Open ↗</a>')
            return _html.escape(s)

        thead = "".join(
            '<th style="background:#1B6CA8;color:#fff;text-align:left;'
            'padding:11px 14px;font-weight:600;white-space:nowrap;">'
            f'{_html.escape(str(c))}</th>'
            for c in cols
        )
        body = ""
        for i, (_, row) in enumerate(df.iterrows()):
            bg = "#f5f8fc" if i % 2 else "#ffffff"
            tds = "".join(
                '<td style="padding:10px 14px;border-bottom:1px solid #e5e9f0;'
                f'vertical-align:top;">{_cell(row[c])}</td>'
                for c in cols
            )
            body += f'<tr style="background:{bg};">{tds}</tr>'

        st.markdown(
            '<div style="overflow-x:auto;border:1px solid #e5e9f0;border-radius:12px;'
            'box-shadow:0 1px 3px rgba(16,41,66,0.06);margin:2px 0 8px 0;">'
            '<table style="border-collapse:collapse;width:100%;font-size:1.04rem;'
            'font-family:Inter,-apple-system,Segoe UI,Roboto,sans-serif;color:#1f2937;">'
            f'<thead><tr>{thead}</tr></thead><tbody>{body}</tbody></table></div>',
            unsafe_allow_html=True,
        )
    except Exception:
        st.dataframe(df, use_container_width=True, hide_index=True)

def create_time_series_plot(df, x_col='date', y_col='value', title='Time Series', 
                            y_label='Value', color='#1f77b4'):
    """
    Create an interactive time series plot using Plotly
    
    Args:
        df: pandas DataFrame
        x_col: Column name for x-axis (dates)
        y_col: Column name for y-axis (values)
        title: Plot title
        y_label: Y-axis label
        color: Line color
    
    Returns:
        plotly.graph_objects.Figure
    """
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=df[x_col],
        y=df[y_col],
        mode='lines+markers',
        name=y_label,
        line=dict(color=color, width=2),
        marker=dict(size=4)
    ))
    
    fig.update_layout(
        title=title,
        xaxis_title='Date',
        yaxis_title=y_label,
        hovermode='x unified',
        template='plotly_white',
        height=400
    )
    
    return fig

def create_comparison_plot(df1, df2, labels=['Scenario 1', 'Scenario 2'], 
                          title='Scenario Comparison', y_label='Value'):
    """
    Create a comparison plot for two time series
    
    Args:
        df1: First DataFrame with 'date' and 'value' columns
        df2: Second DataFrame with 'date' and 'value' columns
        labels: List of labels for the two scenarios
        title: Plot title
        y_label: Y-axis label
    
    Returns:
        plotly.graph_objects.Figure
    """
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=df1['date'],
        y=df1['value'],
        mode='lines',
        name=labels[0],
        line=dict(color='#2E86AB', width=2)
    ))
    
    fig.add_trace(go.Scatter(
        x=df2['date'],
        y=df2['value'],
        mode='lines',
        name=labels[1],
        line=dict(color='#A23B72', width=2)
    ))
    
    fig.update_layout(
        title=title,
        xaxis_title='Date',
        yaxis_title=y_label,
        hovermode='x unified',
        template='plotly_white',
        height=400,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )
    
    return fig

def create_bar_chart(data_dict, title='Bar Chart', x_label='Category', y_label='Value'):
    """
    Create a bar chart from a dictionary
    
    Args:
        data_dict: Dictionary with categories as keys and values
        title: Chart title
        x_label: X-axis label
        y_label: Y-axis label
    
    Returns:
        plotly.graph_objects.Figure
    """
    fig = go.Figure(data=[
        go.Bar(
            x=list(data_dict.keys()),
            y=list(data_dict.values()),
            marker_color='#2E86AB'
        )
    ])
    
    fig.update_layout(
        title=title,
        xaxis_title=x_label,
        yaxis_title=y_label,
        template='plotly_white',
        height=400
    )
    
    return fig

def create_pie_chart(data_dict, title='Distribution'):
    """
    Create a pie chart from a dictionary
    
    Args:
        data_dict: Dictionary with categories as keys and values
        title: Chart title
    
    Returns:
        plotly.graph_objects.Figure
    """
    fig = go.Figure(data=[go.Pie(
        labels=list(data_dict.keys()),
        values=list(data_dict.values()),
        hole=0.3
    )])
    
    fig.update_layout(
        title=title,
        template='plotly_white',
        height=400
    )
    
    return fig

def create_vulnerability_heatmap(data, areas, indices, title='Vulnerability Heatmap'):
    """
    Create a heatmap for vulnerability indices across pilot areas
    
    Args:
        data: 2D array or DataFrame with vulnerability scores
        areas: List of pilot area names
        indices: List of index names (e.g., ['SVI', 'MSRRI'])
        title: Heatmap title
    
    Returns:
        plotly.graph_objects.Figure
    """
    fig = go.Figure(data=go.Heatmap(
        z=data,
        x=indices,
        y=areas,
        colorscale='RdYlGn_r',
        text=data,
        texttemplate='%{text:.2f}',
        textfont={"size": 10},
        colorbar=dict(title="Score")
    ))
    
    fig.update_layout(
        title=title,
        xaxis_title='Vulnerability Index',
        yaxis_title='Pilot Area',
        template='plotly_white',
        height=500
    )
    
    return fig

def create_gauge_chart(value, title='Indicator', max_value=100, 
                      thresholds=[33, 66], colors=['green', 'yellow', 'red']):
    """
    Create a gauge chart for displaying single indicator values
    
    Args:
        value: Current value
        title: Gauge title
        max_value: Maximum value on gauge
        thresholds: List of threshold values
        colors: List of colors for ranges
    
    Returns:
        plotly.graph_objects.Figure
    """
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=value,
        title={'text': title},
        gauge={
            'axis': {'range': [None, max_value]},
            'bar': {'color': "darkblue"},
            'steps': [
                {'range': [0, thresholds[0]], 'color': colors[0]},
                {'range': [thresholds[0], thresholds[1]], 'color': colors[1]},
                {'range': [thresholds[1], max_value], 'color': colors[2]}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': thresholds[1]
            }
        }
    ))
    
    fig.update_layout(
        template='plotly_white',
        height=300
    )
    
    return fig

def create_multi_line_chart(df, x_col, y_cols, title='Multi-line Chart', 
                           y_label='Value', colors=None):
    """
    Create a multi-line chart from DataFrame
    
    Args:
        df: pandas DataFrame
        x_col: Column name for x-axis
        y_cols: List of column names for y-axes
        title: Chart title
        y_label: Y-axis label
        colors: List of colors for lines
    
    Returns:
        plotly.graph_objects.Figure
    """
    if colors is None:
        colors = px.colors.qualitative.Set2
    
    fig = go.Figure()
    
    for i, col in enumerate(y_cols):
        fig.add_trace(go.Scatter(
            x=df[x_col],
            y=df[col],
            mode='lines',
            name=col,
            line=dict(color=colors[i % len(colors)], width=2)
        ))
    
    fig.update_layout(
        title=title,
        xaxis_title=x_col,
        yaxis_title=y_label,
        hovermode='x unified',
        template='plotly_white',
        height=400,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )
    
    return fig

def create_stacked_bar_chart(df, x_col, y_cols, title='Stacked Bar Chart', 
                            y_label='Value'):
    """
    Create a stacked bar chart
    
    Args:
        df: pandas DataFrame
        x_col: Column name for x-axis (categories)
        y_cols: List of column names to stack
        title: Chart title
        y_label: Y-axis label
    
    Returns:
        plotly.graph_objects.Figure
    """
    fig = go.Figure()
    
    for col in y_cols:
        fig.add_trace(go.Bar(
            x=df[x_col],
            y=df[col],
            name=col
        ))
    
    fig.update_layout(
        title=title,
        xaxis_title=x_col,
        yaxis_title=y_label,
        barmode='stack',
        template='plotly_white',
        height=400,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )
    
    return fig

def create_scatter_plot(df, x_col, y_col, color_col=None, size_col=None,
                       title='Scatter Plot', x_label='X', y_label='Y'):
    """
    Create a scatter plot with optional color and size encoding
    
    Args:
        df: pandas DataFrame
        x_col: Column name for x-axis
        y_col: Column name for y-axis
        color_col: Optional column for color encoding
        size_col: Optional column for size encoding
        title: Plot title
        x_label: X-axis label
        y_label: Y-axis label
    
    Returns:
        plotly.graph_objects.Figure
    """
    fig = px.scatter(
        df,
        x=x_col,
        y=y_col,
        color=color_col,
        size=size_col,
        title=title,
        labels={x_col: x_label, y_col: y_label},
        template='plotly_white',
        height=400
    )

    return fig


# ---------------------------------------------------------------------------
# Flexible chart renderer  (requires streamlit at call time)
# ---------------------------------------------------------------------------

# Human-readable labels → internal keys
_CHART_LABELS: dict[str, str] = {
    "Bar chart":      "bar",
    "Line chart":     "line",
    "Stacked bar":    "stacked_bar",
    "Pie / donut":    "pie",
    "Scatter":        "scatter",
    "Gauge":          "gauge",
    "Table":          "table",
}

# Which types are valid for a given dataframe shape
def _available_types(df: "pd.DataFrame", available_types: list[str]) -> list[str]:
    """Return the subset of *available_types* (labels) valid for *df*."""
    rows = len(df)
    cols = [c for c in df.columns if c not in ("indicator_name", "activity", "unit",
                                                 "year", "period", "viz_hint", "source",
                                                 "notes", "country", "pilot_site")]
    numeric_cols = df.select_dtypes(include="number").columns.tolist()
    result = []
    for label in available_types:
        key = _CHART_LABELS.get(label, label)
        if key == "stacked_bar" and len(numeric_cols) < 2:
            continue
        if key == "pie" and rows > 20:
            continue  # pie with many slices is unreadable
        if key == "scatter" and len(numeric_cols) < 2:
            continue
        if key == "gauge" and rows != 1:
            continue  # gauge only for single value
        result.append(label)
    return result or available_types


def render_flexible_chart(
    df: "pd.DataFrame",
    section_key: str,
    country: str,
    title: str = "",
    *,
    available_types: Optional[List[str]] = None,
    x_col: Optional[str] = None,
    y_col: Optional[str] = None,
    y_cols: Optional[List[str]] = None,
    viz_hint: Optional[str] = None,
) -> None:
    """
    Render a chart with a type-selector and a 💾 Save view button.

    Parameters
    ----------
    df             : DataFrame to plot (tidy or wide, depending on chart type)
    section_key    : Unique string identifying this chart section, e.g. "ll_yield"
    country        : Currently selected country/pilot area (used as pref namespace)
    title          : Chart title forwarded to the chart function
    available_types: List of human-readable chart type labels to offer.
                     Defaults to bar + line + table.
    x_col          : Column to use as x-axis for bar/line/scatter
    y_col          : Column to use as y-axis for bar/line/scatter
    y_cols         : Columns to use for multi-line / stacked-bar
    viz_hint       : Preferred chart type from CSV (e.g. "bar", "line").
                     Used as default only when no preference is saved.
    """
    import streamlit as st
    from modules.chart_prefs import get_preference, set_preference

    if available_types is None:
        available_types = ["Bar chart", "Line chart", "Table"]

    valid_labels = _available_types(df, available_types)

    # Determine default: saved pref > viz_hint > first available
    saved = get_preference(country, section_key)
    hint_label = None
    if viz_hint:
        # Map internal key back to label
        reverse = {v: k for k, v in _CHART_LABELS.items()}
        hint_label = reverse.get(viz_hint.lower())

    if saved in valid_labels:
        default_label = saved
    elif hint_label in valid_labels:
        default_label = hint_label
    else:
        default_label = valid_labels[0]

    # Widget row: selectbox + save button side by side
    sel_col, btn_col = st.columns([4, 1])
    with sel_col:
        chosen_label = st.selectbox(
            "Chart type",
            valid_labels,
            index=valid_labels.index(default_label),
            key=f"chart_type_{section_key}_{country}",
            label_visibility="collapsed",
        )
    with btn_col:
        if st.button("💾 Save view", key=f"save_pref_{section_key}_{country}"):
            ok = set_preference(country, section_key, chosen_label)
            if ok:
                st.toast(f"View saved: {chosen_label}", icon="💾")
            else:
                st.toast("Session-only (file not writable)", icon="⚠️")

    chart_key = _CHART_LABELS.get(chosen_label, "bar")

    # ── Render ──────────────────────────────────────────────────────────────
    if df.empty:
        st.info("No data available for this section.")
        return

    # Resolve sensible defaults for x/y
    num_cols = df.select_dtypes(include="number").columns.tolist()
    _x = x_col or (df.columns[0] if len(df.columns) > 0 else None)
    _y = y_col or (num_cols[0] if num_cols else None)
    _ys = y_cols or num_cols[:4]

    if chart_key == "bar":
        if _x and _y:
            fig = go.Figure(data=[go.Bar(
                x=df[_x].astype(str),
                y=df[_y],
                marker_color="#2E86AB",
            )])
            fig.update_layout(title=title, xaxis_title=_x, yaxis_title=_y,
                               template="plotly_white", height=400)
            st.plotly_chart(fig, use_container_width=True)

    elif chart_key == "line":
        if _x and _y:
            fig = go.Figure(data=[go.Scatter(
                x=df[_x].astype(str), y=df[_y],
                mode="lines+markers", line=dict(color="#2E86AB", width=2),
            )])
            fig.update_layout(title=title, xaxis_title=_x, yaxis_title=_y,
                               template="plotly_white", height=400)
            st.plotly_chart(fig, use_container_width=True)

    elif chart_key == "stacked_bar":
        if _x and _ys:
            fig = go.Figure()
            for col in _ys:
                if col in df.columns:
                    fig.add_trace(go.Bar(x=df[_x].astype(str), y=df[col], name=col))
            fig.update_layout(title=title, barmode="stack",
                               template="plotly_white", height=400)
            st.plotly_chart(fig, use_container_width=True)

    elif chart_key == "pie":
        if _x and _y:
            fig = go.Figure(data=[go.Pie(
                labels=df[_x].astype(str), values=df[_y], hole=0.3,
            )])
            fig.update_layout(title=title, template="plotly_white", height=400)
            st.plotly_chart(fig, use_container_width=True)

    elif chart_key == "scatter":
        if len(num_cols) >= 2:
            fig = px.scatter(df, x=num_cols[0], y=num_cols[1], title=title,
                             template="plotly_white", height=400)
            st.plotly_chart(fig, use_container_width=True)

    elif chart_key == "gauge":
        if _y and not df.empty:
            val = float(df[_y].iloc[0])
            fig = go.Figure(go.Indicator(
                mode="gauge+number", value=val,
                title={"text": title or _y},
                gauge={"axis": {"range": [0, max(val * 1.5, 100)]}},
            ))
            fig.update_layout(template="plotly_white", height=300)
            st.plotly_chart(fig, use_container_width=True)

    elif chart_key == "table":
        st.dataframe(df, use_container_width=True)


# ---------------------------------------------------------------------------
# Manifest chart renderer  (called by modules/manifest.py)
# ---------------------------------------------------------------------------

# All chart-type keys understood by render_manifest_chart
_MANIFEST_TYPES: list = [
    "bar", "line", "stacked_bar", "pie", "scatter",
    "box", "gauge", "table", "metric", "text",
]


def _figure_with_secondary(
    df: "pd.DataFrame",
    x: "Optional[str]",
    y: "Optional[str]",
    sec_y: str,
    series: "Optional[str]",
    facet: "Optional[str]",
    chart_type: str,
    title: str,
) -> "go.Figure":
    """Build a make_subplots figure with primary y (bars/lines) and a secondary
    y (dotted lines) per optional facet panel."""
    # Panels from facet
    if facet and facet in df.columns and df[facet].nunique() > 1:
        panels = sorted(df[facet].dropna().astype(str).unique().tolist())
    else:
        panels = [None]
    n = len(panels)
    ncols = min(3, n)
    nrows = (n + ncols - 1) // ncols
    subplot_titles = panels if panels != [None] else [title]  # type: ignore[list-item]

    fig = make_subplots(
        rows=nrows, cols=ncols,
        subplot_titles=[str(t) for t in subplot_titles],
        specs=[[{"secondary_y": True} for _ in range(ncols)] for _ in range(nrows)],
        horizontal_spacing=0.08, vertical_spacing=0.14,
    )

    # Stable colour map per series value
    series_vals: list = (
        df[series].astype(str).unique().tolist()
        if (series and series in df.columns)
        else [None]
    )
    palette = px.colors.qualitative.Plotly
    cmap = {sv: palette[i % len(palette)] for i, sv in enumerate(series_vals)}
    is_bar = chart_type in ("bar", "stacked_bar")

    for i, panel in enumerate(panels):
        r, c = i // ncols + 1, i % ncols + 1
        pdf = df if panel is None else df[df[facet].astype(str) == panel]  # type: ignore[index]
        first_panel = (i == 0)

        for sv in series_vals:
            sdf = pdf if sv is None else pdf[pdf[series].astype(str) == sv]  # type: ignore[index]
            if sdf.empty:
                continue
            name = "" if sv is None else str(sv)
            col = cmap.get(sv, palette[0])

            # Primary trace
            if is_bar:
                fig.add_trace(go.Bar(
                    x=sdf[x], y=sdf[y], name=name, legendgroup=name,
                    marker_color=col, marker_line_width=0, showlegend=first_panel,
                ), row=r, col=c, secondary_y=False)
            else:
                fig.add_trace(go.Scatter(
                    x=sdf[x], y=sdf[y], name=name, legendgroup=name,
                    mode="lines+markers", line=dict(color=col),
                    showlegend=first_panel,
                ), row=r, col=c, secondary_y=False)

            # Secondary trace (dotted line on right axis)
            if sec_y in sdf.columns:
                sec_df = sdf[sdf[sec_y].notna()]
                if not sec_df.empty:
                    sec_name = f"{name} · {sec_y}" if name else sec_y
                    fig.add_trace(go.Scatter(
                        x=sec_df[x], y=sec_df[sec_y],
                        name=sec_name, legendgroup=name,
                        mode="lines+markers",
                        line=dict(color=col, dash="dot"),
                        marker=dict(symbol="diamond"),
                        showlegend=first_panel,
                    ), row=r, col=c, secondary_y=True)

    fig.update_layout(
        title=title,
        barmode=("stack" if chart_type == "stacked_bar" else "group"),
        template="plotly_white",
        height=400 + max(0, nrows - 1) * 260,
        legend_title_text=(series or ""),
        margin=dict(l=40, r=60, t=60, b=40),
    )
    fig.update_yaxes(title_text=(y or ""), secondary_y=False)
    fig.update_yaxes(title_text=sec_y, secondary_y=True)
    return fig


def render_manifest_chart(
    df: "pd.DataFrame",
    chart_type: str = "bar",
    x_field: "Optional[str]" = None,
    y_field: "Optional[str]" = None,
    title: str = "",
    section_key: str = "",
    country: str = "",
    series_field: "Optional[str]" = None,
    facet_field: "Optional[str]" = None,
    sec_y_field: "Optional[str]" = None,
) -> None:
    """Render a chart driven by the data sheet's card columns (Stage 14).

    Supports series (colour), facet (panels), and an optional secondary y-axis
    (dotted line on a right-hand axis). Offers live viewer controls (chart
    type, group-by colour, panels-by, right axis, normalise).

    Supported chart_type values (case-insensitive)
    -----------------------------------------------
    bar, line, stacked_bar, pie, scatter  -> Plotly Express / subplots figures
    box      -> Plotly box
    gauge    -> Indicator gauge(s)
    table    -> st.dataframe
    metric   -> st.metric
    text     -> markdown bullet list
    """
    import streamlit as st

    try:
        _render_manifest_chart_inner(
            df=df, chart_type=chart_type, x_field=x_field, y_field=y_field,
            title=title, section_key=section_key, country=country,
            series_field=series_field, facet_field=facet_field,
            sec_y_field=sec_y_field,
        )
    except Exception:
        st.warning(f"Could not render '{title}'.")


# Candidate columns for auto-detecting a series dimension
_SERIES_CANDIDATES = ["year", "period", "scenario", "series", "season", "site", "pilot_site"]


def _render_manifest_chart_inner(
    df: "pd.DataFrame",
    chart_type: str,
    x_field: "Optional[str]",
    y_field: "Optional[str]",
    title: str,
    section_key: str,
    country: str,
    series_field: "Optional[str]",
    facet_field: "Optional[str]",
    sec_y_field: "Optional[str]",
) -> None:
    import streamlit as st
    from modules.chart_prefs import get_preference, set_preference

    # ── Guard: empty dataframe ─────────────────────────────────────────────
    if df is None or (hasattr(df, "empty") and df.empty):
        st.caption("_No data available for this section._")
        return

    df = df.copy()

    # ── Clean: drop blank x rows; coerce y to numeric ──────────────────────
    _has = lambda col: col and col in df.columns  # noqa: E731

    if x_field and _has(x_field):
        df = df[df[x_field].astype(str).str.strip() != ""]
    if y_field and _has(y_field):
        df[y_field] = pd.to_numeric(df[y_field], errors="coerce")
    if sec_y_field and sec_y_field in df.columns:
        df[sec_y_field] = pd.to_numeric(df[sec_y_field], errors="coerce")

    if df.empty:
        st.caption("_No data available for this section._")
        return

    manifest_type = (chart_type or "bar").strip().lower()
    _SERIES_TYPES = {"bar", "line", "stacked_bar", "table"}

    # ── Resolve effective x and y ──────────────────────────────────────────
    def _num_col():
        nums = df.select_dtypes(include="number").columns.tolist()
        return nums[0] if nums else None

    _x = x_field if _has(x_field) else (df.columns[0] if len(df.columns) > 0 else None)
    _y = y_field if _has(y_field) else _num_col()

    # ── Auto-detect / resolve series dimension ─────────────────────────────
    # Only meaningful for series-capable chart types
    resolved_series: "Optional[str]" = None
    series_candidates: list = []  # columns eligible to be the series dimension

    if manifest_type in _SERIES_TYPES:
        # Collect candidate columns (exclude x, y, card-level metadata cols)
        _exclude = {x_field, y_field, facet_field, sec_y_field, "card", "block", "position",
                    "chart_type", "section", "page", "country", "pilot_site", "source",
                    "notes", "unit", "value_type", "viz_hint", "series", "x", "y",
                    "facet", "sec_y"}
        series_candidates = [
            c for c in df.columns
            if c not in _exclude and df[c].nunique() > 1
        ]
        # Prioritise known dimension names
        priority = [c for c in _SERIES_CANDIDATES if c in series_candidates]
        rest = [c for c in series_candidates if c not in priority]
        series_candidates = priority + rest

        if series_field and _has(series_field):
            resolved_series = series_field
        elif series_field:
            resolved_series = None  # named but absent; auto-detect
        else:
            # Auto: if x values are non-unique, pick first candidate
            if _x and _has(_x) and df[_x].duplicated().any():
                resolved_series = series_candidates[0] if series_candidates else None

    # ── Effective chart type (saved pref wins over manifest default) ───────
    saved_pref = get_preference(country, section_key) if (country and section_key) else None
    _LABEL_TO_KEY = {
        "Bar chart": "bar", "Line chart": "line", "Stacked bar": "stacked_bar",
        "Pie / donut": "pie", "Scatter": "scatter", "Box plot": "box",
        "Gauge": "gauge", "Table": "table", "Metric": "metric", "Text": "text",
    }
    _KEY_TO_LABEL = {v: k for k, v in _LABEL_TO_KEY.items()}
    if saved_pref and saved_pref in _LABEL_TO_KEY:
        effective_type = _LABEL_TO_KEY[saved_pref]
    elif saved_pref and saved_pref in _MANIFEST_TYPES:
        effective_type = saved_pref
    else:
        effective_type = manifest_type

    # ── Viewer controls ────────────────────────────────────────────────────
    # Show compact controls in columns; only display what's meaningful.
    has_series = resolved_series is not None or len(series_candidates) > 0

    # Full chart-type list; stacked_bar only when a series dimension exists
    type_options_keys = ["bar", "line", "stacked_bar", "scatter",
                         "pie", "box", "gauge", "table", "metric", "text"]
    if not has_series:
        type_options_keys = [k for k in type_options_keys if k != "stacked_bar"]
    type_options_labels = [_KEY_TO_LABEL.get(k, k) for k in type_options_keys]

    default_label = _KEY_TO_LABEL.get(effective_type, "Bar chart")
    if default_label not in type_options_labels:
        default_label = type_options_labels[0]

    ctrl_cols = [c for c in [
        True,                         # chart type radio always shown
        len(series_candidates) > 0,   # group-by selectbox
        False,                        # normalise: check below
    ]]
    # group-by + panels-by both appear when candidates exist
    n_ctrl = 1 + (2 if len(series_candidates) > 0 else 0)

    # Right-axis control: numeric columns eligible as secondary measure
    _dual_types = {"bar", "line", "stacked_bar"}
    numeric_cols = df.select_dtypes(include="number").columns.tolist()
    ra_candidates = [
        c for c in numeric_cols
        if c not in {_y, "block", "position", "__norm_y__"}
    ]
    # show_ra is pre-computed against effective_type; actual rendering checks chosen_type
    show_ra = bool(ra_candidates)
    if show_ra:
        n_ctrl += 1

    # Normalise control: only when >=2 series and ranges differ by >10x
    show_normalise = False
    if resolved_series and _y and _has(_y) and _x and _has(_x):
        series_vals = df[resolved_series].astype(str).unique()
        if len(series_vals) >= 2:
            ranges = []
            for sv in series_vals:
                sub = df[df[resolved_series].astype(str) == sv][_y].dropna()
                if len(sub) >= 1:
                    rng = sub.max() - sub.min()
                    ranges.append(rng if rng > 0 else sub.max())
            if len(ranges) >= 2 and max(ranges) > 10 * min(r for r in ranges if r > 0):
                show_normalise = True
    if show_normalise:
        n_ctrl += 1

    ctrl_widths = [3] + [2] * (n_ctrl - 1)
    ctrl_col_objs = st.columns(ctrl_widths + [1])  # last col = save button

    with ctrl_col_objs[0]:
        chosen_label = st.selectbox(
            "Chart type",
            type_options_labels,
            index=type_options_labels.index(default_label),
            key=f"mfchart_type_{section_key}",
            label_visibility="collapsed",
        )
        chosen_type = _LABEL_TO_KEY.get(chosen_label, "bar")

    # Group-by selectbox
    chosen_series = resolved_series
    ctrl_idx = 1
    if len(series_candidates) > 0:
        gb_options = ["(none)"] + series_candidates
        default_gb = resolved_series if resolved_series in series_candidates else "(none)"
        # Add "swap axis ⇄ series" option when series is active
        if resolved_series:
            gb_options = gb_options + ["swap axis ⇄ series"]
        with ctrl_col_objs[ctrl_idx]:
            chosen_gb = st.selectbox(
                "Group by",
                gb_options,
                index=gb_options.index(default_gb) if default_gb in gb_options else 0,
                key=f"mfchart_groupby_{section_key}",
                label_visibility="collapsed",
            )
        if chosen_gb == "(none)":
            chosen_series = None
        elif chosen_gb == "swap axis ⇄ series":
            # Swap roles only: the old series column becomes the x-axis and the
            # old x column becomes the colour/legend dimension. Do NOT move the
            # column data — swapping both data and roles cancels out and only
            # mislabels the axes.
            if resolved_series and _x and _has(_x) and _has(resolved_series):
                _x, chosen_series = resolved_series, _x
        else:
            chosen_series = chosen_gb
        ctrl_idx += 1

    # Panels-by selectbox
    chosen_facet = facet_field  # default from card; may be overridden by viewer
    if len(series_candidates) > 0:
        pb_options = ["(none)"] + series_candidates
        default_pf = facet_field if (facet_field in series_candidates) else "(none)"
        with ctrl_col_objs[ctrl_idx]:
            chosen_pf = st.selectbox(
                "Panels by",
                pb_options,
                index=pb_options.index(default_pf) if default_pf in pb_options else 0,
                key=f"mfchart_facet_{section_key}",
                label_visibility="collapsed",
            )
        chosen_facet = None if chosen_pf == "(none)" else chosen_pf
        ctrl_idx += 1

    # Right-axis selectbox
    chosen_sec_y: "Optional[str]" = sec_y_field if (_has(sec_y_field) if sec_y_field else False) else None
    if show_ra and chosen_type in _dual_types and ra_candidates:
        ra_options = ["(none)"] + ra_candidates
        default_ra = sec_y_field if (sec_y_field in ra_candidates) else "(none)"
        with ctrl_col_objs[ctrl_idx]:
            chosen_ra = st.selectbox(
                "Right axis",
                ra_options,
                index=ra_options.index(default_ra) if default_ra in ra_options else 0,
                key=f"mfchart_secy_{section_key}",
                label_visibility="collapsed",
            )
        chosen_sec_y = None if chosen_ra == "(none)" else chosen_ra
        ctrl_idx += 1

    # Normalise checkbox
    normalise = False
    if show_normalise:
        with ctrl_col_objs[ctrl_idx]:
            normalise = st.checkbox(
                "Normalise scales",
                key=f"mfchart_norm_{section_key}",
            )
        ctrl_idx += 1

    # Save-view button
    with ctrl_col_objs[-1]:
        if chosen_type not in ("gauge", "pie", "scatter", "box", "metric", "text"):
            if st.button("💾", key=f"mfchart_save_{section_key}_{country}",
                         help="Save chart type preference"):
                ok = set_preference(country, section_key,
                                    _KEY_TO_LABEL.get(chosen_type, chosen_type))
                st.toast(
                    f"View saved: {chosen_type}" if ok else "Session-only (file not writable)",
                    icon="💾" if ok else "⚠️",
                )

    # ── Apply normalise ───────────────────────────────────────────────────
    y_axis_label = _y or ""
    if normalise and chosen_series and _y and _has(_y) and _x and _has(_x):
        df = df.copy()
        norm_col = "__norm_y__"
        df[norm_col] = np.nan
        for sv in df[chosen_series].astype(str).unique():
            mask = df[chosen_series].astype(str) == sv
            vals = df.loc[mask, _y].copy()
            baseline = vals.dropna().iloc[0] if not vals.dropna().empty else None
            if baseline and baseline != 0:
                df.loc[mask, norm_col] = (vals / baseline) * 100
            else:
                _min, _max = vals.min(), vals.max()
                rng = _max - _min
                df.loc[mask, norm_col] = ((vals - _min) / rng * 100) if rng else vals
        _y = norm_col
        y_axis_label = "Index (base = 100)"

    # ── Aggregate duplicate (x, series, facet) combinations ─────────────────
    # Prevents Plotly from stacking multiple rows sharing the same key,
    # which produced inflated bar heights with white divider lines.
    _agg_types = {"bar", "line", "stacked_bar"}   # scatter kept row-level
    if chosen_type in _agg_types and _x and _has(_x) and _y and _has(_y):
        gkeys = [k for k in (_x, chosen_series, chosen_facet) if k and _has(k)]
        gkeys = list(dict.fromkeys(gkeys))  # dedupe, preserve order
        if gkeys and df.duplicated(subset=gkeys).any():
            valcols = [c for c in (_y, chosen_sec_y) if c and _has(c) and c not in gkeys]
            valcols = list(dict.fromkeys(valcols))
            for c in valcols:
                df[c] = pd.to_numeric(df[c], errors="coerce")
            df = df.groupby(gkeys, as_index=False, dropna=False)[valcols].mean()

    # ── Check numeric data for chartable types ─────────────────────────────
    if chosen_type not in ("table", "text", "metric", "gauge") and _y and _has(_y):
        if df[_y].dropna().empty:
            st.info("No numeric data to plot yet.")
            return

    # ── Special types (unchanged) ──────────────────────────────────────────
    if chosen_type == "metric":
        _yc = y_field if _has(y_field) else _num_col()
        if _yc:
            valid = df[_yc].dropna()
            val = valid.iloc[0] if not valid.empty else None
            if val is not None:
                st.metric(label=title or _yc, value=f"{float(val):,.4g}")
            else:
                st.caption("_No value_")
        else:
            st.caption("Check x_field / y_field — column not found.")
        return

    if chosen_type == "text":
        _col = (
            x_field if _has(x_field)
            else ("label" if "label" in df.columns
                  else (df.columns[0] if len(df.columns) else None))
        )
        if _col:
            for val in df[_col].dropna().astype(str):
                st.markdown(f"- {val}")
        else:
            st.caption("Check x_field / y_field — column not found.")
        return

    if chosen_type == "box":
        _yc = y_field if _has(y_field) else _num_col()
        if not _yc:
            st.caption("Check x_field / y_field — column not found.")
            return
        fig = px.box(df, x=x_field if _has(x_field) else None, y=_yc,
                     title=title or _yc, template="plotly_white", height=400)
        st.plotly_chart(fig, use_container_width=True)
        return

    if chosen_type == "gauge":
        _yc = y_field if _has(y_field) else _num_col()
        if not _yc:
            st.caption("Check x_field / y_field — column not found.")
            return
        _label_col = (
            x_field if _has(x_field)
            else ("indicator_name" if "indicator_name" in df.columns else None)
        )
        valid_rows = df[df[_yc].notna()].copy()
        if valid_rows.empty:
            st.caption("_No values for gauge._")
            return
        n = len(valid_rows)
        batch = min(n, 4)
        for start in range(0, n, batch):
            sub = valid_rows.iloc[start:start + batch]
            sub_cols = st.columns(len(sub))
            for col, (_, row) in zip(sub_cols, sub.iterrows()):
                with col:
                    val = float(row[_yc])
                    lbl = str(row[_label_col]) if _label_col else (title or _yc)
                    fig = go.Figure(go.Indicator(
                        mode="gauge+number",
                        value=val,
                        title={"text": lbl},
                        gauge={"axis": {"range": [0, max(val * 1.5, 1)]}},
                    ))
                    fig.update_layout(template="plotly_white", height=260)
                    st.plotly_chart(fig, use_container_width=True)
        return

    # ── Table ──────────────────────────────────────────────────────────────
    if chosen_type == "table":
        if chosen_series and _y and _has(_y) and _x and _has(_x) and _has(chosen_series):
            try:
                pivot_idx = [_x]
                if chosen_facet and _has(chosen_facet) and chosen_facet != _x:
                    pivot_idx = [chosen_facet, _x]
                pivot = df.pivot_table(index=pivot_idx, columns=chosen_series, values=_y,
                                       aggfunc="first").reset_index()
                pivot.columns.name = None
                _render_pretty_table(pivot)
                return
            except Exception:
                pass
        _render_pretty_table(df)
        return

    # ── Plotly figure types (bar, line, stacked_bar, pie, scatter) ─────────
    if not _x or not _y:
        st.caption("Check x_field / y_field — column not found.")
        return

    color_arg = chosen_series if (chosen_series and _has(chosen_series)) else None

    # ── Dual-axis branch (make_subplots) ──────────────────────────────────
    if (chosen_sec_y and _has(chosen_sec_y)
            and chosen_type in ("bar", "line", "stacked_bar")):
        fig = _figure_with_secondary(
            df=df, x=_x, y=_y, sec_y=chosen_sec_y,
            series=chosen_series if (chosen_series and _has(chosen_series)) else None,
            facet=chosen_facet if (chosen_facet and _has(chosen_facet)) else None,
            chart_type=chosen_type, title=title,
        )
        st.plotly_chart(fig, use_container_width=True)
        return

    # ── Standard px path (no secondary axis) ─────────────────────────────
    facet_col_arg = (
        chosen_facet
        if (chosen_facet and _has(chosen_facet) and df[chosen_facet].nunique() > 1)
        else None
    )
    n_panels = df[chosen_facet].nunique() if facet_col_arg else 1
    facet_wrap = min(3, n_panels) if facet_col_arg else None
    # Scale height slightly for wrapped panels
    panel_height = 400 + max(0, (n_panels - 1)) * 60

    if chosen_type == "bar":
        fig = px.bar(df, x=_x, y=_y, color=color_arg,
                     barmode="group", title=title,
                     facet_col=facet_col_arg, facet_col_wrap=facet_wrap,
                     template="plotly_white", height=panel_height)
        fig.update_traces(marker_line_width=0)

    elif chosen_type == "stacked_bar":
        fig = px.bar(df, x=_x, y=_y, color=color_arg,
                     barmode="stack", title=title,
                     facet_col=facet_col_arg, facet_col_wrap=facet_wrap,
                     template="plotly_white", height=panel_height)
        fig.update_traces(marker_line_width=0)

    elif chosen_type == "line":
        fig = px.line(df, x=_x, y=_y, color=color_arg,
                      markers=True, title=title,
                      facet_col=facet_col_arg, facet_col_wrap=facet_wrap,
                      template="plotly_white", height=panel_height)

    elif chosen_type == "pie":
        fig = px.pie(df, names=_x, values=_y, title=title,
                     template="plotly_white", height=400, hole=0.3)

    elif chosen_type == "scatter":
        fig = px.scatter(df, x=_x, y=_y, color=color_arg,
                         title=title,
                         facet_col=facet_col_arg, facet_col_wrap=facet_wrap,
                         template="plotly_white", height=panel_height)

    else:
        fig = px.bar(df, x=_x, y=_y, color=color_arg,
                     barmode="group", title=title,
                     facet_col=facet_col_arg, facet_col_wrap=facet_wrap,
                     template="plotly_white", height=panel_height)

    # Tidy panel annotation labels (strip "column=" prefix)
    if facet_col_arg:
        fig.for_each_annotation(lambda a: a.update(text=a.text.split("=")[-1]))

    fig.update_layout(
        legend_title_text=chosen_series or "",
        yaxis_title=y_axis_label,
        margin=dict(l=40, r=20, t=50, b=40),
    )
    st.plotly_chart(fig, use_container_width=True)


