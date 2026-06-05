"""
Knowledge Dissemination Page — manifest-driven.

All tabs and output tables come from the workbook:
  - content sheet     → section/tab declarations + narrative text
  - dissemination sheet → one table figure per tab (filtered by category)
"""

import streamlit as st
from modules.manifest import render_page
from modules.manifest_check import render_manifest_check
from config.pilot_areas import get_pilot_area_list

st.set_page_config(page_title="Dissemination", page_icon="📢", layout="wide")

from modules.ui import apply_theme
apply_theme()

st.title("📢 Knowledge Dissemination")
st.markdown("Access project outputs — reports, videos, blogs, training materials, and more.")

with st.sidebar:
    st.markdown("### 🎛️ Controls")
    selected_area = st.selectbox("Pilot Area", get_pilot_area_list(), key="diss_area")

    st.markdown("---")
    if st.button("🔄 Refresh data", use_container_width=True,
                 help="Force-reload all partner data from disk"):
        st.cache_data.clear()
        st.rerun()

    st.markdown("---")
    render_manifest_check(selected_area)

render_page(selected_area, "dissemination")

# ── Footer ───────────────────────────────────────────────────────────────────
st.markdown("---")
col1, col2 = st.columns(2)
with col1:
    st.markdown("### 📞 Contact")
    st.markdown("[abcdrybasin.wdpp@gmail.com](mailto:abcdrybasin.wdpp@gmail.com)")
with col2:
    st.markdown("### 🔗 Project")
    st.markdown(
        "[GitHub Repository](https://github.com/ABCDryBASIN-Project/ABCDryBASIN-Knowledge-Portal)"
    )

st.markdown(
    """
    All materials are licensed under Creative Commons (CC BY 4.0) unless otherwise stated.

    © 2025 ABCDryBASIN Project
""",
    unsafe_allow_html=True,
)
