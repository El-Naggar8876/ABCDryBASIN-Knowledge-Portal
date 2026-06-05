"""
Living Labs Page (Stage 9 — manifest-driven sections)

Section structure comes from data/<country>/content.csv:
  - section key "sites", kind=map  → folium Demo Sites map
  - section key "results", kind=charts → manifest chart cards

Partners can rename tabs, reorder, or add sections via content.csv.
"""

import streamlit as st
import folium
from streamlit_folium import st_folium

from modules.manifest import render_page
import modules.data_loader as dl
from config.pilot_areas import (
    get_pilot_area_list, get_pilot_area_info, INTERVENTION_TYPES,
)

st.set_page_config(page_title="Living Labs", page_icon="🌱", layout="wide")

from modules.ui import apply_theme
apply_theme()

st.title("🌱 Living Labs")

# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### 🎛️ Controls")
    pilot_areas = get_pilot_area_list()
    selected_area = st.selectbox("Pilot Area", pilot_areas, key="living_lab_area")

    st.markdown("---")
    if st.button("🔄 Refresh data", use_container_width=True,
                 help="Force-reload all partner CSVs from disk"):
        st.cache_data.clear()
        st.rerun()

    st.markdown("---")
    from modules.manifest_check import render_manifest_check
    render_manifest_check(selected_area)

    st.markdown("---")
    st.markdown("### 🌾 Intervention Types")
    for _intervention, _details in INTERVENTION_TYPES.items():
        st.markdown(f"{_details['icon']} {_details['name']}")


# ── Special renderer: folium Demo Sites map ───────────────────────────────────
def _render_sites_map(country: str) -> None:
    sites_df, is_sites_demo = dl.get_sites(country)
    area_info = get_pilot_area_info(country)

    m = folium.Map(
        location=area_info["center"],
        zoom_start=area_info["zoom"] + 1,
        tiles="OpenStreetMap",
    )

    for _, site in sites_df.iterrows():
        intervention_type = site.get("intervention_type", "soil_enrichment")
        details = INTERVENTION_TYPES.get(
            intervention_type, INTERVENTION_TYPES["soil_enrichment"]
        )
        icon_color = (
            "green"  if intervention_type == "soil_enrichment"
            else "blue"   if intervention_type == "water_harvesting"
            else "orange" if intervention_type == "intercropping"
            else "red"
        )
        try:
            lat, lon = float(site["lat"]), float(site["lon"])
        except (TypeError, ValueError):
            continue
        folium.Marker(
            location=[lat, lon],
            popup=(
                f"<b>{site['site_name']}</b><br>"
                f"{details['icon']} {details['name']}<br>"
                f"<i>Status: {site.get('status', 'Active')}</i>"
            ),
            tooltip=f"{site['site_name']} — {details['name']}",
            icon=folium.Icon(color=icon_color, icon="leaf"),
        ).add_to(m)

    st_folium(m, width=None, height=500)

    if is_sites_demo:
        st.caption(
            "📍 Site locations are placeholders. "
            "Drop `sites.csv` into `data/<Country>/` for real coordinates."
        )

    if not sites_df.empty:
        st.markdown("#### Demo Site Details")

        def _fmt(t: str) -> str:
            info = INTERVENTION_TYPES.get(t, {})
            return f"{info.get('icon','')} {info.get('name', t)}"

        disp = sites_df.copy()
        disp["Intervention"] = disp["intervention_type"].apply(_fmt)
        disp["Location"] = disp.apply(
            lambda r: f"{r['lat']:.4f}, {r['lon']:.4f}", axis=1
        )
        st.dataframe(
            disp[["site_name", "Intervention", "Location", "status"]].rename(
                columns={"site_name": "Site Name", "status": "Status"}
            ),
            use_container_width=True, hide_index=True,
        )


# ── Page body — section/tab structure comes from content.csv ─────────────────
render_page(
    selected_area,
    "living_labs",
    special_renderers={"map": _render_sites_map},
)
