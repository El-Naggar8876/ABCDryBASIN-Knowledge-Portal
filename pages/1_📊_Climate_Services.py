"""
Climate Services Page
Country-clipped GEE layers (precipitation, NDVI, land cover, elevation,
and climate-service layers) with time-series and statistics tabs.

All raster layers are clipped to the selected pilot country's real boundary
(FAO GAUL 2015) so only that country is shown.
"""

import streamlit as st
import ee
import folium
from streamlit_folium import st_folium
from datetime import datetime, timedelta
import pandas as pd

from modules.gee_auth import initialize_gee
from modules.gee_data import (
    get_precipitation_data, get_ndvi_data, get_thematic_layer,
    create_region_geometry, create_country_geometry,
    get_time_series, calculate_drought_statistics
)
from modules.visualizations import create_time_series_plot, create_comparison_plot, render_flexible_chart
import modules.data_loader as dl
from config.pilot_areas import get_pilot_area_info, get_pilot_area_list
from config.datasets import (
    HYDROCLIMATIC_DATASETS, DROUGHT_INDICES, THEMATIC_MAPS,
    CLIMATE_SERVICES, AREAS_OF_INTEREST, WAPOR_LAYERS,
)
from modules.climate_services import (
    cs_default_window, cs_tile_lst, cs_tile_soil_moisture,
    cs_tile_wapor, wapor_legend,
)

st.set_page_config(page_title="Climate Services", page_icon="🛰️", layout="wide")

from modules.ui import apply_theme
apply_theme()

# Initialize GEE
if not initialize_gee():
    st.error("Failed to initialize Google Earth Engine")
    st.stop()

st.title("🛰️ Climate Services")
st.markdown("Country-clipped climate and drought layers, time series, and statistics.")

# Sidebar
with st.sidebar:
    st.markdown("### 🎛️ Controls")

    # Pilot area selection
    pilot_areas = get_pilot_area_list()
    selected_area = st.selectbox("Pilot Area", pilot_areas, key="data_pilot_area")

    # Date range
    st.markdown("#### 📅 Date Range")
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input(
            "Start Date",
            value=datetime(2020, 1, 1),
            min_value=datetime(2000, 1, 1),
            max_value=datetime.now()
        )
    with col2:
        end_date = st.date_input(
            "End Date",
            value=datetime.now(),
            min_value=datetime(2000, 1, 1),
            max_value=datetime.now()
        )

    # Layer selection
    st.markdown("#### 🗺️ Map Layers")

    show_precipitation = st.checkbox("Precipitation (CHIRPS)", value=False)
    show_ndvi = st.checkbox("NDVI", value=True)
    show_landcover = st.checkbox("Land Cover", value=False)
    show_elevation = st.checkbox("Elevation", value=False)
    show_demo_sites = st.checkbox("Demo Sites", value=True)

    # Climate Services layers (same level as the other layers, per-country)
    st.markdown("#### 🛰️ Climate Services")
    show_lst  = st.checkbox("Land Surface Temperature (MODIS)", value=False, key="cs_lst")
    show_soil = st.checkbox("Soil Moisture (SMAP)", value=False, key="cs_soil")

    st.markdown("**WaPOR — FAO water productivity**")
    _wapor_choice = st.radio(
        "Spatial level",
        ["Level 1 (~250 m, in GEE)", "Level 2 (~100 m, uploaded asset)"],
        key="wapor_level",
    )
    wapor_level = "L2" if "Level 2" in _wapor_choice else "L1"
    wapor_res = st.selectbox(
        "Temporal aggregation",
        ["Dekadal", "Monthly", "Annual"],
        key="wapor_res",
        help="WaPOR is published dekadally in GEE. Monthly/Annual are aggregated "
             "from the dekadal data over the WaPOR date range below.",
    )
    # Dedicated WaPOR date range (separate from the global range above).
    # AETI/RET v3: 2018→present;  NPP v2: 2009→2023-03.
    _wapor_dates = st.date_input(
        "WaPOR date range",
        value=(datetime(2022, 1, 1), datetime(2022, 12, 31)),
        min_value=datetime(2009, 1, 1),
        max_value=datetime.now(),
        key="wapor_dates",
        help="The WaPOR layers average the dekadal data over THIS window.",
    )
    if isinstance(_wapor_dates, (list, tuple)) and len(_wapor_dates) == 2:
        _wapor_start, _wapor_end = _wapor_dates
    elif isinstance(_wapor_dates, (list, tuple)) and _wapor_dates:
        _wapor_start = _wapor_end = _wapor_dates[0]
    else:
        _wapor_start = _wapor_end = _wapor_dates
    wapor_start_str = _wapor_start.strftime("%Y-%m-%d")
    wapor_end_str   = _wapor_end.strftime("%Y-%m-%d")

    show_aeti = st.checkbox("Evapotranspiration — WaPOR AETI", value=False, key="cs_aeti")
    show_npp  = st.checkbox("Net Primary Productivity — WaPOR NPP", value=False, key="cs_npp")
    show_ret  = st.checkbox("Reference ET — WaPOR RET", value=False, key="cs_ret")

# Get pilot area info; clip everything to the country's real boundary (FAO GAUL)
area_info = get_pilot_area_info(selected_area)
region = create_country_geometry(selected_area)
if region is None:
    region = create_region_geometry(area_info['bounds'])  # bbox fallback

# Date strings shared by every GEE layer so the maps represent the chosen window
_start_str = start_date.strftime("%Y-%m-%d")
_end_str   = end_date.strftime("%Y-%m-%d")

# Main content
tab1, tab2, tab3 = st.tabs(["🗺️ Interactive Map", "📈 Time Series", "📊 Statistics"])

with tab1:
    st.markdown("### Interactive Map")
    st.markdown(f"**Selected Area:** {selected_area}")

    # Create base map centred on the selected pilot area
    m = folium.Map(
        location=area_info["center"],
        zoom_start=area_info["zoom"],
        tiles="OpenStreetMap",
    )

    # Add satellite basemap option
    folium.TileLayer(
        tiles='https://mt1.google.com/vt/lyrs=s&x={x}&y={y}&z={z}',
        attr='Google Satellite',
        name='Satellite',
        overlay=False
    ).add_to(m)

    try:
        # Add layers based on selection (all clipped to the country boundary)
        if show_precipitation:
            with st.spinner("Loading precipitation data..."):
                precip_data = get_precipitation_data(
                    region,
                    start_date.strftime("%Y-%m-%d"),
                    end_date.strftime("%Y-%m-%d"),
                    "CHIRPS"
                )
                if precip_data:
                    precip_mean = precip_data.mean().clip(region)
                    vis_params = HYDROCLIMATIC_DATASETS["CHIRPS"]["vis_params"]
                    map_id = precip_mean.getMapId(vis_params)
                    folium.TileLayer(
                        tiles=map_id['tile_fetcher'].url_format,
                        attr='CHIRPS Precipitation',
                        name='Precipitation',
                        overlay=True,
                        opacity=0.7
                    ).add_to(m)

        if show_ndvi:
            with st.spinner("Loading NDVI data..."):
                ndvi_data = get_ndvi_data(
                    region,
                    start_date.strftime("%Y-%m-%d"),
                    end_date.strftime("%Y-%m-%d")
                )
                if ndvi_data:
                    ndvi_mean = ndvi_data.mean().clip(region)
                    vis_params = DROUGHT_INDICES["NDVI"]["vis_params"]
                    map_id = ndvi_mean.getMapId(vis_params)
                    folium.TileLayer(
                        tiles=map_id['tile_fetcher'].url_format,
                        attr='MODIS NDVI',
                        name='NDVI',
                        overlay=True,
                        opacity=0.7
                    ).add_to(m)

        if show_landcover:
            with st.spinner("Loading land cover data..."):
                landcover = get_thematic_layer("LANDCOVER", region)
                if landcover:
                    vis_params = THEMATIC_MAPS["LANDCOVER"]["vis_params"]
                    map_id = landcover.getMapId(vis_params)
                    folium.TileLayer(
                        tiles=map_id['tile_fetcher'].url_format,
                        attr='MODIS Land Cover',
                        name='Land Cover',
                        overlay=True,
                        opacity=0.7
                    ).add_to(m)

        if show_elevation:
            with st.spinner("Loading elevation data..."):
                elevation = get_thematic_layer("ELEVATION", region)
                if elevation:
                    vis_params = THEMATIC_MAPS["ELEVATION"]["vis_params"]
                    map_id = elevation.getMapId(vis_params)
                    folium.TileLayer(
                        tiles=map_id['tile_fetcher'].url_format,
                        attr='SRTM Elevation',
                        name='Elevation',
                        overlay=True,
                        opacity=0.7
                    ).add_to(m)

        # Add demo sites from sites.csv (or config fallback)
        if show_demo_sites:
            sites_df, is_sites_demo = dl.get_sites(selected_area)
            for _, site in sites_df.iterrows():
                try:
                    lat, lon = float(site['lat']), float(site['lon'])
                except (TypeError, ValueError):
                    continue
                folium.Marker(
                    location=[lat, lon],
                    popup=f"<b>{site['site_name']}</b><br>{str(site.get('intervention_type','')).replace('_', ' ').title()}",
                    tooltip=site['site_name'],
                    icon=folium.Icon(color='red', icon='info-sign')
                ).add_to(m)

        # ── Climate Services layers (selected country) ──────────────────────
        if show_lst:
            with st.spinner("Loading Land Surface Temperature…"):
                _url = cs_tile_lst(_start_str, _end_str, selected_area)
                if _url:
                    folium.TileLayer(
                        tiles=_url, attr="MODIS LST | NASA LP DAAC",
                        name="Land Surface Temperature",
                        overlay=True, opacity=0.8,
                    ).add_to(m)
                else:
                    st.warning("LST: GEE returned no data for the default window.")

        if show_soil:
            with st.spinner("Loading Soil Moisture (SMAP)…"):
                _url = cs_tile_soil_moisture(_start_str, _end_str, selected_area)
                if _url:
                    folium.TileLayer(
                        tiles=_url, attr="SMAP Soil Moisture | NASA NSIDC",
                        name="Soil Moisture",
                        overlay=True, opacity=0.8,
                    ).add_to(m)
                else:
                    st.warning("Soil moisture: GEE returned no data for the default window.")

        # WaPOR water-productivity layers (Level 1 public / Level 2 uploaded asset)
        _wapor_requests = [
            ("AETI", show_aeti, "Evapotranspiration (WaPOR AETI)"),
            ("NPP",  show_npp,  "Net Primary Productivity (WaPOR NPP)"),
            ("RET",  show_ret,  "Reference ET (WaPOR RET)"),
        ]
        _wapor_legend_entries = []
        for _prod, _on, _label in _wapor_requests:
            if not _on:
                continue
            with st.spinner(f"Loading {_label} [{wapor_level}, {wapor_res}]…"):
                _res = cs_tile_wapor(_prod, wapor_level, selected_area,
                                     wapor_start_str, wapor_end_str, wapor_res)
                if _res:
                    folium.TileLayer(
                        tiles=_res["url"], attr=f"FAO WaPOR {wapor_level} {wapor_res} | {_label}",
                        name=f"{_label} ({wapor_res}, {wapor_start_str}→{wapor_end_str})",
                        overlay=True, opacity=0.8,
                    ).add_to(m)
                    # Data-driven legend entry (real percentile range for this window)
                    _wapor_legend_entries.append(
                        (_label,
                         {"min": _res["vmin"], "max": _res["vmax"], "palette": _res["palette"]},
                         _res["unit"], 1.0, 0.0)
                    )
                elif wapor_level == "L2":
                    st.info(
                        f"{_label}: no Level-2 asset configured yet. Upload the WaPOR "
                        f"L2 GeoTIFFs to your GEE project and set `l2_id` for '{_prod}' "
                        f"in config/datasets.py → WAPOR_LAYERS. (Level 1 works now.)"
                    )
                else:
                    st.warning(f"{_label}: GEE returned no data for {wapor_start_str}→{wapor_end_str}.")

        # ── Build colour-legend chips for the active continuous layers ──────
        # (title, vis_params, unit, scale_factor, offset) — shown in physical
        # units = raw * scale + offset. Rendered in Streamlit below the map
        # (reliable; folium fixed-position legends don't show inside st_folium).
        _legend_specs = []
        if show_precipitation:
            _legend_specs.append(("Precipitation",
                                  HYDROCLIMATIC_DATASETS["CHIRPS"]["vis_params"], "mm/day", 1.0, 0.0))
        if show_ndvi:
            _legend_specs.append(("NDVI",
                                  DROUGHT_INDICES["NDVI"]["vis_params"], "index", 0.0001, 0.0))
        if show_elevation:
            _legend_specs.append(("Elevation",
                                  THEMATIC_MAPS["ELEVATION"]["vis_params"], "m", 1.0, 0.0))
        if show_lst:
            _legend_specs.append(("Land Surface Temp",
                                  CLIMATE_SERVICES["LST"]["vis_params"], "°C", 0.02, -273.15))
        if show_soil:
            _legend_specs.append(("Soil Moisture",
                                  CLIMATE_SERVICES["SOIL_MOISTURE"]["vis_params"], "m³/m³", 1.0, 0.0))
        # WaPOR legend entries use the data-driven percentile range computed above
        _legend_specs.extend(_wapor_legend_entries)

        import re as _re

        def _fmt(v):
            return f"{round(v, 2):g}"

        def _css_color(c):
            c = str(c).strip()
            if c.startswith("#"):
                return c
            if _re.fullmatch(r"[0-9a-fA-F]{3,8}", c):   # bare hex (no '#')
                return "#" + c
            return c                                     # named colour (e.g. 'blue')

        _chips = ""
        for _title, _vp, _unit, _sc, _off in _legend_specs:
            _pal = _vp.get("palette")
            if not _pal or "min" not in _vp or "max" not in _vp:
                continue
            _grad = ", ".join(_css_color(c) for c in _pal)
            _vmin = _vp["min"] * _sc + _off
            _vmax = _vp["max"] * _sc + _off
            _vmid = (_vmin + _vmax) / 2.0
            _chips += (
                '<div style="flex:0 0 170px;background:#ffffff;border:1px solid #e3e3e8;'
                'border-radius:8px;padding:9px 11px;box-shadow:0 1px 2px rgba(0,0,0,0.06);">'
                '<div style="font-size:12px;font-weight:600;color:#1f2937;margin-bottom:6px;">'
                f'{_title} <span style="color:#6b7280;font-weight:400;">({_unit})</span></div>'
                '<div style="height:12px;border-radius:6px;border:1px solid #cbd5e1;'
                f'background:linear-gradient(to right,{_grad});"></div>'
                '<div style="display:flex;justify-content:space-between;font-size:10px;'
                'color:#4b5563;margin-top:4px;">'
                f'<span>{_fmt(_vmin)}</span><span>{_fmt(_vmid)}</span><span>{_fmt(_vmax)}</span>'
                '</div></div>'
            )
        # Add layer control
        folium.LayerControl().add_to(m)

        # Display map
        st_folium(m, width=None, height=600)

        # Render the colour legend directly below the map (reliable in Streamlit;
        # folium root-html legends often do not survive st_folium's iframe).
        if _chips:
            st.markdown(
                '<div style="margin-top:10px;font-family:-apple-system,Segoe UI,Roboto,sans-serif;">'
                '<div style="font-size:13px;font-weight:700;color:#111827;margin-bottom:8px;">'
                'Map legend</div>'
                '<div style="display:flex;flex-wrap:wrap;gap:10px;">'
                f'{_chips}</div></div>',
                unsafe_allow_html=True,
            )

    except Exception as e:
        st.error(f"Error loading map layers: {str(e)}")

    # Legend
    with st.expander("📖 Layer Information"):
        st.markdown("""
        **Base layers:**
        - **Precipitation (CHIRPS)**: Daily precipitation estimates in mm/day
        - **NDVI**: Normalized Difference Vegetation Index (vegetation health)
        - **Land Cover**: MODIS land cover classification
        - **Elevation**: SRTM digital elevation model
        - **Demo Sites**: Living Lab demonstration sites

        **Climate Services layers:**
        - **Land Surface Temperature** (MODIS MOD11A2)
        - **Soil Moisture** (SMAP SPL3SMP_E)
        - **WaPOR AETI** — actual evapotranspiration & interception (FAO WaPOR v3, mm/day)
        - **WaPOR NPP** — net primary productivity / biomass (FAO WaPOR v3, gC/m²/day)
        - **WaPOR RET** — reference evapotranspiration (FAO WaPOR v3, mm/day)

        WaPOR **Level 1** (~250 m) is public in GEE and works now. **Level 2** (~100 m)
        requires uploading the WaPOR L2 GeoTIFFs to your GEE project and setting
        `l2_id` in `config/datasets.py → WAPOR_LAYERS`.

        All raster layers are clipped to the selected country's boundary (FAO GAUL 2015).
        """)

with tab2:
    st.markdown("### Time Series Analysis")

    col1, col2 = st.columns(2)

    with col1:
        dataset_type = st.selectbox(
            "Select Dataset",
            ["Precipitation", "NDVI", "Temperature"],
            key="ts_dataset"
        )

    with col2:
        aggregation = st.selectbox(
            "Aggregation",
            ["Monthly", "Seasonal", "Annual"],
            key="ts_agg"
        )

    if st.button("Generate Time Series", type="primary"):
        with st.spinner("Extracting time series data..."):
            try:
                if dataset_type == "Precipitation":
                    data = get_precipitation_data(
                        region,
                        start_date.strftime("%Y-%m-%d"),
                        end_date.strftime("%Y-%m-%d"),
                        "CHIRPS"
                    )
                    if data:
                        ts_df = get_time_series(data, region, "precipitation", scale=5566)
                        if not ts_df.empty:
                            render_flexible_chart(
                                ts_df,
                                section_key="de_ts_precip",
                                country=selected_area,
                                title=f"Precipitation Time Series - {selected_area}",
                                available_types=["Line chart", "Bar chart", "Table"],
                                x_col="date", y_col="value",
                                viz_hint="line",
                            )
                            csv = ts_df.to_csv(index=False)
                            st.download_button(
                                label="📥 Download Data (CSV)",
                                data=csv,
                                file_name=f"precipitation_{selected_area}_{start_date}_{end_date}.csv",
                                mime="text/csv"
                            )
                        else:
                            st.warning("No data available for the selected period")

                elif dataset_type == "NDVI":
                    data = get_ndvi_data(
                        region,
                        start_date.strftime("%Y-%m-%d"),
                        end_date.strftime("%Y-%m-%d")
                    )
                    if data:
                        ts_df = get_time_series(data, region, "NDVI", scale=1000)
                        if not ts_df.empty:
                            ts_df['value'] = ts_df['value'] / 10000.0
                            render_flexible_chart(
                                ts_df,
                                section_key="de_ts_ndvi",
                                country=selected_area,
                                title=f"NDVI Time Series - {selected_area}",
                                available_types=["Line chart", "Bar chart", "Table"],
                                x_col="date", y_col="value",
                                viz_hint="line",
                            )
                            csv = ts_df.to_csv(index=False)
                            st.download_button(
                                label="📥 Download Data (CSV)",
                                data=csv,
                                file_name=f"ndvi_{selected_area}_{start_date}_{end_date}.csv",
                                mime="text/csv"
                            )
                        else:
                            st.warning("No data available for the selected period")

            except Exception as e:
                st.error(f"Error generating time series: {str(e)}")

with tab3:
    st.markdown("### Drought Statistics")

    col1, col2, col3 = st.columns(3)

    if st.button("Calculate Statistics", type="primary", key="calc_stats"):
        with st.spinner("Calculating statistics..."):
            try:
                stats = calculate_drought_statistics(
                    region,
                    start_date.strftime("%Y-%m-%d"),
                    end_date.strftime("%Y-%m-%d")
                )

                if stats:
                    with col1:
                        st.metric(
                            "Mean Precipitation",
                            f"{stats.get('mean_precipitation', 0):.2f} mm/day",
                            help="Average precipitation over the selected period"
                        )

                    with col2:
                        st.metric(
                            "Mean NDVI",
                            f"{stats.get('mean_ndvi', 0):.3f}",
                            help="Average vegetation index"
                        )

                    with col3:
                        st.metric(
                            "Analysis Period",
                            f"{(end_date - start_date).days} days",
                            help="Number of days analyzed"
                        )

                    st.success("✅ Statistics calculated successfully")
                else:
                    st.error("Failed to calculate statistics")

            except Exception as e:
                st.error(f"Error calculating statistics: {str(e)}")

    # Additional info
    st.markdown("---")
    st.info("""
    **💡 Analysis Tips:**
    - Compare statistics across different time periods to identify trends
    - Low NDVI values may indicate drought stress on vegetation
    - Precipitation patterns help assess water availability
    - Use longer time periods for more robust statistics
    """)
