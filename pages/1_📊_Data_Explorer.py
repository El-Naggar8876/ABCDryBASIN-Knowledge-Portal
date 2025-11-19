"""
Data Explorer Page
Interactive map with GEE layers and time-series visualization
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
    create_region_geometry, get_time_series, calculate_drought_statistics
)
from modules.visualizations import create_time_series_plot, create_comparison_plot
from config.pilot_areas import get_pilot_area_info, get_pilot_area_list
from config.datasets import HYDROCLIMATIC_DATASETS, DROUGHT_INDICES, THEMATIC_MAPS

st.set_page_config(page_title="Data Explorer", page_icon="📊", layout="wide")

# Initialize GEE
if not initialize_gee():
    st.error("Failed to initialize Google Earth Engine")
    st.stop()

st.title("📊 Data Explorer")
st.markdown("Explore geospatial data, drought indices, and temporal trends")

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

# Get pilot area info
area_info = get_pilot_area_info(selected_area)
region = create_region_geometry(area_info['bounds'])

# Main content
tab1, tab2, tab3 = st.tabs(["🗺️ Interactive Map", "📈 Time Series", "📊 Statistics"])

with tab1:
    st.markdown("### Interactive Map")
    st.markdown(f"**Selected Area:** {selected_area}")
    
    # Create base map
    m = folium.Map(
        location=area_info['center'],
        zoom_start=area_info['zoom'],
        tiles='OpenStreetMap'
    )
    
    # Add satellite basemap option
    folium.TileLayer(
        tiles='https://mt1.google.com/vt/lyrs=s&x={x}&y={y}&z={z}',
        attr='Google Satellite',
        name='Satellite',
        overlay=False
    ).add_to(m)
    
    try:
        # Add layers based on selection
        if show_precipitation:
            with st.spinner("Loading precipitation data..."):
                precip_data = get_precipitation_data(
                    region,
                    start_date.strftime("%Y-%m-%d"),
                    end_date.strftime("%Y-%m-%d"),
                    "CHIRPS"
                )
                if precip_data:
                    precip_mean = precip_data.mean()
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
                    ndvi_mean = ndvi_data.mean()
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
        
        # Add demo sites
        if show_demo_sites:
            for site in area_info.get('demo_sites', []):
                folium.Marker(
                    location=[site['lat'], site['lon']],
                    popup=f"<b>{site['name']}</b><br>{site['type'].replace('_', ' ').title()}",
                    tooltip=site['name'],
                    icon=folium.Icon(color='red', icon='info-sign')
                ).add_to(m)
        
        # Add layer control
        folium.LayerControl().add_to(m)
        
        # Display map
        st_folium(m, width=None, height=600)
        
    except Exception as e:
        st.error(f"Error loading map layers: {str(e)}")
    
    # Legend
    with st.expander("📖 Layer Information"):
        st.markdown("""
        **Available Layers:**
        - **Precipitation (CHIRPS)**: Daily precipitation estimates in mm/day
        - **NDVI**: Normalized Difference Vegetation Index (vegetation health)
        - **Land Cover**: MODIS land cover classification
        - **Elevation**: SRTM digital elevation model
        - **Demo Sites**: Living Lab demonstration sites
        
        **Color Scales:**
        - Precipitation: White (low) → Purple (high)
        - NDVI: Brown (low vegetation) → Dark green (high vegetation)
        - Elevation: Green (low) → White (high)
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
                            fig = create_time_series_plot(
                                ts_df,
                                title=f"Precipitation Time Series - {selected_area}",
                                y_label="Precipitation (mm/day)",
                                color="#2196F3"
                            )
                            st.plotly_chart(fig, use_container_width=True)
                            
                            # Download option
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
                            # Scale NDVI values
                            ts_df['value'] = ts_df['value'] / 10000.0
                            
                            fig = create_time_series_plot(
                                ts_df,
                                title=f"NDVI Time Series - {selected_area}",
                                y_label="NDVI",
                                color="#4CAF50"
                            )
                            st.plotly_chart(fig, use_container_width=True)
                            
                            # Download option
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
