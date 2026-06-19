"""
Central UI theme for the ABCDryBASIN Knowledge Portal.

`apply_theme()` injects a single block of professional CSS used by every page.
It is purely cosmetic — it changes typography, colours, spacing, tabs, sidebar,
buttons, metrics, tables and expanders. It does NOT change any data flow,
manifest logic, or Excel/GEE connections.

Usage (top of each page, right after st.set_page_config):

    from modules.ui import apply_theme
    apply_theme()
"""

import streamlit as st

# Brand palette (built around the existing primary #2E86AB)
_PRIMARY      = "#1B6CA8"   # deep brand blue (headers, active tab, accents)
_PRIMARY_SOFT = "#2E86AB"   # lighter brand blue
_INK          = "#0f2942"   # near-navy text for headings
_TEXT         = "#1f2937"
_MUTED        = "#64748b"
_LINE         = "#e5e9f0"
_BG_SOFT      = "#f5f8fc"


def apply_theme() -> None:
    """Inject the global stylesheet. Safe to call on every page / rerun."""
    st.markdown(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

        :root {{
            --abc-primary: {_PRIMARY};
            --abc-primary-soft: {_PRIMARY_SOFT};
            --abc-ink: {_INK};
            --abc-muted: {_MUTED};
            --abc-line: {_LINE};
            --abc-bg-soft: {_BG_SOFT};
        }}

        /* ---- Base typography & canvas -------------------------------------- */
        html, body, [class*="css"] {{
            font-family: 'Inter', -apple-system, "Segoe UI", Roboto, sans-serif;
            color: {_TEXT};
            font-size: 16px;
        }}

        /* Soft, appealing page background instead of flat white */
        [data-testid="stAppViewContainer"] {{
            background: linear-gradient(180deg, #eef3f9 0%, #e7eef7 100%);
        }}
        [data-testid="stHeader"] {{ background: transparent; }}

        /* Content sits on a clean white 'sheet' over the tinted canvas */
        [data-testid="stAppViewContainer"] .block-container {{
            background: #ffffff;
            border: 1px solid {_LINE};
            border-radius: 16px;
            padding: 2rem 2.4rem 2.6rem 2.4rem !important;
            margin-top: 1.1rem;
            box-shadow: 0 6px 24px rgba(16,41,66,0.07);
            max-width: 1340px;
        }}

        /* ---- Headings ------------------------------------------------------- */
        h1, .stTitle {{
            font-weight: 800 !important;
            color: {_INK} !important;
            letter-spacing: -0.02em;
        }}
        h2 {{ font-weight: 700 !important; color: #13324f !important; letter-spacing: -0.01em; }}
        h3 {{ font-weight: 700 !important; color: {_PRIMARY} !important; }}

        /* Accent rule under the page title (h1) */
        h1::after {{
            content: "";
            display: block;
            width: 64px;
            height: 4px;
            margin-top: 10px;
            border-radius: 4px;
            background: linear-gradient(90deg, {_PRIMARY}, {_PRIMARY_SOFT});
        }}

        /* ---- Tabs (make them prominent, pill-underline style) --------------- */
        .stTabs [data-baseweb="tab-list"] {{
            gap: 6px;
            border-bottom: 2px solid {_LINE};
            margin-bottom: 0.4rem;
        }}
        .stTabs [data-baseweb="tab"] {{
            height: auto;
            padding: 12px 24px;
            background: transparent;
            border-radius: 10px 10px 0 0;
            transition: all .15s ease;
        }}
        /* the label text is rendered inside a <p>; size it there */
        .stTabs [data-baseweb="tab"] p {{
            font-size: 1.22rem !important;
            font-weight: 600 !important;
            color: {_MUTED};
            margin: 0;
        }}
        .stTabs [data-baseweb="tab"]:hover {{ background: {_BG_SOFT}; }}
        .stTabs [data-baseweb="tab"]:hover p {{ color: {_PRIMARY}; }}
        .stTabs [aria-selected="true"] p {{
            color: {_PRIMARY} !important;
            font-weight: 700 !important;
        }}
        /* the moving underline indicator baseweb draws */
        .stTabs [data-baseweb="tab-highlight"] {{
            background-color: {_PRIMARY} !important;
            height: 3px;
        }}

        /* ---- Sidebar -------------------------------------------------------- */
        [data-testid="stSidebar"] {{
            background: linear-gradient(180deg, #F2F7FC 0%, #E8F0FA 100%);
            border-right: 1px solid {_LINE};
        }}
        [data-testid="stSidebar"] h1,
        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3 {{
            color: {_INK} !important;
        }}
        /* page-navigation links: pill style + branded active page */
        [data-testid="stSidebarNav"] a {{
            border-radius: 8px;
            margin: 1px 8px;
            padding: 5px 10px;
            transition: background .15s ease;
        }}
        [data-testid="stSidebarNav"] a:hover {{
            background: #E1ECF8;
        }}
        [data-testid="stSidebarNav"] a[aria-current="page"] {{
            background: {_PRIMARY};
        }}
        [data-testid="stSidebarNav"] a[aria-current="page"] * {{
            color: #FFFFFF !important;
        }}
        /* The deploy entry file must stay app.py; relabel its menu item to "Home" */
        [data-testid="stSidebarNav"] li:first-child a span {{ font-size: 0 !important; }}
        [data-testid="stSidebarNav"] li:first-child a::after {{
            content: "Home";
            font-size: 0.95rem;
            font-weight: 600;
            color: inherit;
        }}
        /* select boxes & inputs in the sidebar — clean, on-white */
        [data-testid="stSidebar"] [data-baseweb="select"] > div {{
            border-radius: 8px;
            border-color: #C8D6E5;
            background: #FFFFFF;
        }}
        [data-testid="stSidebar"] [data-baseweb="select"] > div:hover {{
            border-color: {_PRIMARY};
        }}
        [data-testid="stSidebar"] [data-baseweb="input"] > div,
        [data-testid="stSidebar"] [data-baseweb="base-input"] {{
            border-radius: 8px;
            background: #FFFFFF;
        }}

        /* ---- Buttons -------------------------------------------------------- */
        .stButton > button, .stDownloadButton > button {{
            border-radius: 8px;
            font-weight: 600;
            border: 1px solid {_LINE};
            transition: all .15s ease;
        }}
        .stButton > button:hover, .stDownloadButton > button:hover {{
            border-color: {_PRIMARY};
            color: {_PRIMARY};
        }}
        /* primary-styled buttons */
        .stButton > button[kind="primary"] {{
            background: linear-gradient(90deg, {_PRIMARY}, {_PRIMARY_SOFT});
            border: none;
            color: #fff;
        }}

        /* ---- Metrics as soft cards ----------------------------------------- */
        [data-testid="stMetric"] {{
            background: #ffffff;
            border: 1px solid {_LINE};
            border-left: 4px solid {_PRIMARY};
            border-radius: 10px;
            padding: 14px 16px;
            box-shadow: 0 1px 3px rgba(16,41,66,0.06);
        }}
        [data-testid="stMetricLabel"] {{ color: {_MUTED}; font-weight: 600; }}

        /* ---- Expanders ------------------------------------------------------ */
        [data-testid="stExpander"] {{
            border: 1px solid {_LINE};
            border-radius: 10px;
            overflow: hidden;
        }}
        [data-testid="stExpander"] summary {{
            font-weight: 600;
            color: {_INK};
        }}

        /* ---- Dataframes / tables (larger & cleaner) ------------------------ */
        [data-testid="stDataFrame"], [data-testid="stTable"] {{
            border: 1px solid {_LINE};
            border-radius: 12px;
            overflow: hidden;
            font-size: 1.04rem;
            box-shadow: 0 1px 3px rgba(16,41,66,0.05);
        }}
        /* interactive dataframe: bolder, tinted column headers */
        [data-testid="stDataFrame"] [role="columnheader"] {{
            background: {_BG_SOFT} !important;
            color: {_INK} !important;
            font-weight: 700 !important;
            font-size: 1.0rem !important;
        }}
        /* static st.table: full-width with a branded header */
        [data-testid="stTable"] table {{ width: 100%; font-size: 1.04rem; }}
        [data-testid="stTable"] thead th {{
            background: {_PRIMARY};
            color: #ffffff;
            font-weight: 600;
            padding: 11px 14px;
            text-align: left;
        }}
        [data-testid="stTable"] tbody td {{
            padding: 10px 14px;
            border-bottom: 1px solid {_LINE};
        }}
        [data-testid="stTable"] tbody tr:nth-child(even) {{ background: {_BG_SOFT}; }}

        /* ---- Tab panel spacing --------------------------------------------- */
        .stTabs [data-baseweb="tab-panel"] {{ padding-top: 1rem; }}

        /* ---- Alerts a touch softer ----------------------------------------- */
        [data-testid="stAlert"] {{ border-radius: 10px; }}

        /* ---- Horizontal rules ---------------------------------------------- */
        hr {{ border-color: {_LINE}; }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def page_header(title: str, subtitle: str = "", icon: str = "") -> None:
    """Optional polished page header (title + subtitle band).

    Cosmetic only. Pages may keep using st.title() instead — this is offered for
    a more branded look where desired.
    """
    _icon = f"{icon} " if icon else ""
    _sub = (
        f'<div style="color:{_MUTED};font-size:1.02rem;margin-top:2px;">{subtitle}</div>'
        if subtitle else ""
    )
    st.markdown(
        f"""
        <div style="margin:0 0 0.6rem 0;">
            <div style="font-size:2rem;font-weight:800;color:{_INK};
                        letter-spacing:-0.02em;">{_icon}{title}</div>
            <div style="width:64px;height:4px;border-radius:4px;margin-top:8px;
                        background:linear-gradient(90deg,{_PRIMARY},{_PRIMARY_SOFT});"></div>
            {_sub}
        </div>
        """,
        unsafe_allow_html=True,
    )
