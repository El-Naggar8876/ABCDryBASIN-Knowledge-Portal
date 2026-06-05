"""
Socioeconomic Analysis Page (Stage 8 — manifest-driven)

All text and chart sections come from:
  data/<country>/content.csv   (element text)
  data/<country>/layout.csv    (section cards)

Add those files to unlock this page for a given country.
"""

import streamlit as st
import pandas as pd
from modules.manifest import render_page
from modules.visualizations import create_vulnerability_heatmap
import modules.data_loader as dl
from config.pilot_areas import get_pilot_area_list

st.set_page_config(page_title="Socioeconomic Analysis", page_icon="💰", layout="wide")

from modules.ui import apply_theme
apply_theme()

st.title("💰 Socioeconomic Analysis")

# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### 🎛️ Controls")
    pilot_areas = get_pilot_area_list()
    selected_area = st.selectbox("Pilot Area", pilot_areas, key="socio_pilot_area")

    st.markdown("---")
    if st.button("🔄 Refresh data", use_container_width=True,
                 help="Force-reload all partner CSVs from disk"):
        st.cache_data.clear()
        st.rerun()

    st.markdown("---")
    from modules.manifest_check import render_manifest_check
    render_manifest_check(selected_area)

# ── Manifest-driven content ──────────────────────────────────────────────────
PAGE = "socioeconomic"

render_page(selected_area, PAGE)

# ── Multi-country vulnerability heatmap (supplemental, all-country view) ─────
st.markdown("---")
with st.expander("🌍 Vulnerability Comparison Across All Pilot Areas", expanded=False):
    vuln_df, is_vuln_demo = dl.get_vulnerability_df()
    if is_vuln_demo or vuln_df.empty:
        st.info(
            "📭 No vulnerability data uploaded yet.  "
            "Add `theme=Vulnerability` rows to each country's `socioeconomic.csv`."
        )
    else:
        _VULN_MAP = {
            "Social Vulnerability Index": "SVI",
            "MSRRI":                      "MSRRI",
            "Drought Risk":               "Drought Risk",
            "Climate Vulnerability":      "Climate Vuln.",
        }
        _col_order = list(_VULN_MAP.values())

        wide = (
            vuln_df[vuln_df["indicator_name"].isin(_VULN_MAP)]
            .pivot_table(
                index="country", columns="indicator_name",
                values="value", aggfunc="mean",
            )
            .reindex(dl.COUNTRIES)
            .rename(columns=_VULN_MAP)
        )
        avail = [c for c in _col_order if c in wide.columns]
        if avail:
            fig = create_vulnerability_heatmap(
                wide[avail].values,
                wide.index.tolist(),
                avail,
                "Vulnerability Indices Across Pilot Areas",
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No matching vulnerability indicator names found.")
