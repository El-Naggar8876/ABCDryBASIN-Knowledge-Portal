"""
Stakeholder Participation Page — manifest-driven.

All tabs, text, and figures come from the workbook:
  - content sheet  → section/tab declarations + narrative text
  - stakeholder sheet → figure-definition rows + data pool
Partners add/rename/reorder sections and figures in the workbook; no page code
changes are needed.
"""

import streamlit as st
from modules.manifest import render_page
from modules.manifest_check import render_manifest_check
from config.pilot_areas import get_pilot_area_list

st.set_page_config(page_title="Stakeholder Participation", page_icon="👥", layout="wide")

from modules.ui import apply_theme
apply_theme()

st.title("👥 Stakeholder Participation")

with st.sidebar:
    st.markdown("### 🎛️ Controls")
    selected_area = st.selectbox("Pilot Area", get_pilot_area_list(), key="stakeholder_area")

    st.markdown("---")
    if st.button("🔄 Refresh data", use_container_width=True,
                 help="Force-reload all partner data from disk"):
        st.cache_data.clear()
        st.rerun()

    st.markdown("---")
    render_manifest_check(selected_area)

render_page(selected_area, "stakeholder")
