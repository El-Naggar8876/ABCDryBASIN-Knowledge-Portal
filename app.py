"""
ABCDryBASIN Knowledge Portal
Main Streamlit Dashboard Application
"""

import streamlit as st
from pathlib import Path
from modules.gee_auth import initialize_gee, gee_status_indicator
from config.pilot_areas import get_pilot_area_list, get_pilot_area_info
import modules.data_loader as _dl

_LOGO = Path(__file__).parent / "assets" / "abcdrybasin-logo.png"

# Page configuration
st.set_page_config(
    page_title="ABCDryBASIN Knowledge Portal",
    page_icon=str(_LOGO) if _LOGO.exists() else "🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #2E86AB;
        text-align: center;
        padding: 1rem 0;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        padding-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #2E86AB;
    }
    .info-box {
        background-color: #e7f3ff;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #2196F3;
        margin: 1rem 0;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
    }
    .stTabs [data-baseweb="tab"] {
        height: 3rem;
        padding-left: 1.5rem;
        padding-right: 1.5rem;
    }
    </style>
""", unsafe_allow_html=True)

# Apply the shared professional theme (typography, tabs, sidebar, cards, …)
from modules.ui import apply_theme
apply_theme()

# Initialize Google Earth Engine
@st.cache_resource
def init_gee():
    """Initialize GEE with caching"""
    return initialize_gee()

# Main app
@st.cache_data(ttl=300)
def _home_metrics() -> dict:
    """Compute honest homepage stats from real uploaded CSVs."""
    import pandas as pd
    from config.datasets import (
        HYDROCLIMATIC_DATASETS, DROUGHT_INDICES, THEMATIC_MAPS,
        CLIMATE_SCENARIOS, CLIMATE_SERVICES,
    )

    # Countries with at least one non-empty CSV
    countries_with_data = sum(
        1 for c in _dl.COUNTRIES
        if any(
            _dl._load(c, f) is not None and not _dl._load(c, f).empty
            for f in ("socioeconomic.csv", "living_labs.csv", "stakeholder.csv",
                       "dissemination.csv", "sites.csv")
        )
    )

    # GEE dataset count
    n_layers = (
        len(HYDROCLIMATIC_DATASETS)
        + len(DROUGHT_INDICES)
        + len(THEMATIC_MAPS)
        + len(CLIMATE_SCENARIOS)
        + len(CLIMATE_SERVICES)
    )

    # Living Lab sites (rows across all sites.csv)
    n_sites = sum(
        len(df) for c in _dl.COUNTRIES
        for df, is_d in [_dl.get_sites(c)] if not is_d
    )

    # Distinct indicator names from real CSVs
    indicator_frames = []
    for c in _dl.COUNTRIES:
        for fname in ("socioeconomic.csv", "living_labs.csv"):
            df = _dl._load(c, fname)
            if df is not None and not df.empty and "indicator_name" in df.columns:
                indicator_frames.append(df[["indicator_name"]])
    n_indicators = (
        pd.concat(indicator_frames, ignore_index=True)["indicator_name"].nunique()
        if indicator_frames else 0
    )

    return {
        "countries": countries_with_data,
        "layers": n_layers,
        "sites": n_sites,
        "indicators": n_indicators,
    }


def main():
    # Header
    st.markdown('<div class="main-header">🌍 ABCDryBASIN Knowledge Portal</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="sub-header">Interactive Dashboard for Drought Resilience Decision Support</div>',
        unsafe_allow_html=True
    )
    
    # Initialize GEE
    with st.spinner("Connecting to Google Earth Engine..."):
        gee_initialized = init_gee()
    
    if not gee_initialized:
        st.error("⚠️ Failed to connect to Google Earth Engine. Please check your credentials.")
        st.stop()
    
    # Sidebar
    with st.sidebar:
        if _LOGO.exists():
            st.image(str(_LOGO), use_container_width=True)
        else:
            st.markdown("**🌍 ABCDryBASIN**")

        # GEE status banner intentionally hidden for a cleaner UI
        # (connection still initialised above via init_gee()).

        st.markdown("### 📍 Select Pilot Area")
        pilot_areas = get_pilot_area_list()
        selected_area = st.selectbox(
            "Choose a pilot area:",
            pilot_areas,
            index=0,
            help="Select a pilot area to explore data and analyses"
        )
        
        # Display pilot area info
        if selected_area:
            area_info = get_pilot_area_info(selected_area)
            st.markdown(f"**{area_info['name']}**")
            st.caption(area_info['description'])
        
        st.markdown("---")

        # Data cache refresh
        st.markdown("### 🔄 Data")
        if st.button("🔄 Refresh data", use_container_width=True, help="Force-reload all partner CSVs from disk (bypasses the 5-minute cache)"):
            st.cache_data.clear()
            st.success("Cache cleared — reloading…")
            st.rerun()

        st.markdown("---")

        # ── Data-status panel ──────────────────────────────────────────
        with st.expander("📋 Data status"):
            from pathlib import Path as _P
            import os
            _DATA_ROOT = _P(__file__).parent / "data"
            _COUNTRIES  = ["Egypt", "Ethiopia", "Jordan", "Lebanon",
                           "Nigeria", "Tunisia", "Yemen"]
            _real_mtimes = []
            for _c in _COUNTRIES:
                _csvs = list((_DATA_ROOT / _c).glob("*.csv")) if (_DATA_ROOT / _c).exists() else []
                _non_empty = [f for f in _csvs if f.stat().st_size > 0 and f.name != ".gitkeep"]
                if _non_empty:
                    st.markdown(f"✅ **{_c}** — real data")
                    _real_mtimes.extend(f.stat().st_mtime for f in _non_empty)
                else:
                    st.markdown(f"⚪ {_c} — demo data")
            if _real_mtimes:
                import datetime as _dt
                _last = _dt.datetime.fromtimestamp(max(_real_mtimes)).strftime("%Y-%m-%d")
                st.caption(f"Last updated: {_last}")
            else:
                st.caption("Last updated: — (demo data)")

        st.markdown("---")

        # ── Manifest check panel ───────────────────────────────────────
        from modules.manifest_check import render_manifest_check
        render_manifest_check(selected_area)

        st.markdown("---")

        st.markdown("### ℹ️ About")
        st.markdown("""
        This dashboard integrates:
        - 🛰️ Satellite data (GEE)
        - 📊 Socioeconomic indicators
        - 🌱 Living Lab results
        - 👥 Stakeholder participation
        - 📚 Knowledge dissemination
        """)
        
        st.markdown("---")
        st.markdown("### 📞 Contact")
        st.markdown(
            "[Project Website](https://github.com/ABCDryBASIN-Project/ABCDryBASIN-Knowledge-Portal) "
            "| [Support](mailto:abcdrybasin.wdpp@gmail.com)"
        )
    
    # Main content area
    col1, col2, col3, col4 = st.columns(4)
    _metrics = _home_metrics()

    with col1:
        st.metric(
            label="Pilot Areas",
            value=str(_metrics["countries"]) if _metrics["countries"] else "0",
            delta="Countries with data",
        )

    with col2:
        st.metric(
            label="Data Layers",
            value=str(_metrics["layers"]) if _metrics["layers"] else "0",
            delta="GEE Datasets",
        )

    with col3:
        st.metric(
            label="Living Labs",
            value=str(_metrics["sites"]) if _metrics["sites"] else "0",
            delta="Uploaded Sites",
        )

    with col4:
        st.metric(
            label="Indicators",
            value=str(_metrics["indicators"]) if _metrics["indicators"] else "0",
            delta="Distinct Metrics",
        )
    
    st.markdown("---")

    # ── Manifest-driven home text (content.csv, page=home) ────────────────
    from modules.manifest import render_text as _render_text
    _render_text(selected_area, "home")

    # Footer
    st.markdown("---")
    st.markdown("""
<div style="text-align: center; color: #666; padding: 1rem;">
    <small>ABCDryBASIN Knowledge Portal © 2025 | Powered by Google Earth Engine &amp; Streamlit</small>
</div>
""", unsafe_allow_html=True)

if __name__ == "__main__":
    main()
