"""
Living Labs Page
Display Living Lab interventions, results, and demo sites
"""

import streamlit as st
import pandas as pd
import numpy as np
import folium
from streamlit_folium import st_folium

from modules.visualizations import (
    create_bar_chart, create_multi_line_chart, create_stacked_bar_chart
)
from modules.utils import create_sample_living_lab_data
from config.pilot_areas import get_pilot_area_list, get_pilot_area_info, INTERVENTION_TYPES

st.set_page_config(page_title="Living Labs", page_icon="🌱", layout="wide")

st.title("🌱 Living Labs")
st.markdown("Explore climate-smart interventions and their results")

# Sidebar
with st.sidebar:
    st.markdown("### 🎛️ Controls")
    pilot_areas = get_pilot_area_list()
    selected_area = st.selectbox("Pilot Area", pilot_areas, key="living_lab_area")
    
    st.markdown("---")
    st.markdown("### 🌾 Interventions")
    for intervention, details in INTERVENTION_TYPES.items():
        st.markdown(f"{details['icon']} {details['name']}")

# Main content
tab1, tab2, tab3, tab4 = st.tabs([
    "🗺️ Demo Sites",
    "📊 Results Overview",
    "🌾 Intervention Details",
    "📈 Impact Analysis"
])

with tab1:
    st.markdown(f"### Living Lab Demo Sites - {selected_area}")
    
    # Get area info
    area_info = get_pilot_area_info(selected_area)
    
    # Create map with demo sites
    m = folium.Map(
        location=area_info['center'],
        zoom_start=area_info['zoom'] + 1,
        tiles='OpenStreetMap'
    )
    
    # Add demo sites with different colors based on intervention type
    for site in area_info.get('demo_sites', []):
        intervention_type = site['type']
        details = INTERVENTION_TYPES[intervention_type]
        
        folium.Marker(
            location=[site['lat'], site['lon']],
            popup=f"""
                <b>{site['name']}</b><br>
                {details['icon']} {details['name']}<br>
                <i>Click for details</i>
            """,
            tooltip=f"{site['name']} - {details['name']}",
            icon=folium.Icon(
                color='green' if intervention_type == 'soil_enrichment'
                else 'blue' if intervention_type == 'water_harvesting'
                else 'orange' if intervention_type == 'intercropping'
                else 'red',
                icon='leaf'
            )
        ).add_to(m)
    
    # Display map
    st_folium(m, width=None, height=500)
    
    # Site details table
    st.markdown("#### Demo Site Details")
    
    site_data = []
    for site in area_info.get('demo_sites', []):
        intervention_type = site['type']
        details = INTERVENTION_TYPES[intervention_type]
        site_data.append({
            'Site Name': site['name'],
            'Intervention': f"{details['icon']} {details['name']}",
            'Location': f"{site['lat']:.4f}, {site['lon']:.4f}",
            'Status': 'Active'
        })
    
    df = pd.DataFrame(site_data)
    st.dataframe(df, use_container_width=True, hide_index=True)

with tab2:
    st.markdown(f"### Results Overview - {selected_area}")
    
    # Get sample living lab data
    lab_data = create_sample_living_lab_data(selected_area)
    
    # Summary metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        avg_yield = np.mean([
            lab_data['soil_enrichment']['yield_increase'],
            lab_data['intercropping']['yield_increase']
        ])
        st.metric(
            "Avg Yield Increase",
            f"{avg_yield:.1f}%",
            delta="vs baseline",
            help="Average yield improvement across interventions"
        )
    
    with col2:
        water_saved = lab_data['water_harvesting']['water_saved']
        st.metric(
            "Water Saved",
            f"{water_saved:.0f} m³",
            delta="per season",
            help="Total water conserved through harvesting"
        )
    
    with col3:
        soil_loss = lab_data['erosion_control']['soil_loss_reduction']
        st.metric(
            "Soil Loss Reduction",
            f"{soil_loss:.0f}%",
            delta="improvement",
            help="Reduction in soil erosion"
        )
    
    with col4:
        st.metric(
            "Active Sites",
            len(area_info.get('demo_sites', [])),
            help="Number of demonstration sites"
        )
    
    st.markdown("---")
    
    # Intervention comparison
    st.markdown("#### Intervention Performance Comparison")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Yield increases
        yield_data = {
            '🌱 Soil Enrichment': lab_data['soil_enrichment']['yield_increase'],
            '🌾 Intercropping': lab_data['intercropping']['yield_increase']
        }
        fig = create_bar_chart(
            yield_data,
            "Yield Increase by Intervention",
            "Intervention",
            "Yield Increase (%)"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Water and soil metrics
        impact_data = {
            '💧 Water Saved (m³)': lab_data['water_harvesting']['water_saved'] / 10,
            '🛡️ Soil Loss Reduction (%)': lab_data['erosion_control']['soil_loss_reduction'],
            '🌿 Irrigation Efficiency (%)': lab_data['water_harvesting']['irrigation_efficiency']
        }
        fig = create_bar_chart(
            impact_data,
            "Resource Conservation Metrics",
            "Metric",
            "Value"
        )
        st.plotly_chart(fig, use_container_width=True)

with tab3:
    st.markdown("### Intervention Details")
    
    # Select intervention
    intervention = st.selectbox(
        "Select Intervention",
        ["Soil Enrichment", "Intercropping", "Water Harvesting", "Erosion Control"],
        key="intervention_select"
    )
    
    # Display intervention-specific details
    if intervention == "Soil Enrichment":
        st.markdown("#### 🌱 Soil Enrichment")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown("""
            **Objective:** Improve soil fertility and water retention capacity
            
            **Methods:**
            - Organic matter addition (compost, manure)
            - Cover cropping with legumes
            - Biochar application
            - Mulching techniques
            
            **Benefits:**
            - Increased crop yields
            - Better water retention
            - Enhanced soil structure
            - Carbon sequestration
            """)
        
        with col2:
            st.metric(
                "Yield Increase",
                f"{lab_data['soil_enrichment']['yield_increase']:.1f}%"
            )
            st.metric(
                "Soil Organic Matter",
                f"{lab_data['soil_enrichment']['soil_organic_matter']:.1f}%"
            )
            st.metric(
                "Water Retention",
                f"+{lab_data['soil_enrichment']['water_retention']:.0f}%"
            )
        
        # Timeline
        st.markdown("#### Implementation Timeline")
        timeline_data = pd.DataFrame({
            'Month': ['Month 1', 'Month 3', 'Month 6', 'Month 12'],
            'Organic Matter (%)': [1.5, 2.2, 3.0, lab_data['soil_enrichment']['soil_organic_matter']],
            'Yield (rel. to baseline)': [100, 110, 120, 100 + lab_data['soil_enrichment']['yield_increase']]
        })
        
        fig = create_multi_line_chart(
            timeline_data,
            'Month',
            ['Organic Matter (%)', 'Yield (rel. to baseline)'],
            "Soil Enrichment Progress",
            "Value"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    elif intervention == "Intercropping":
        st.markdown("#### 🌾 Intercropping")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown("""
            **Objective:** Maximize land use efficiency and biodiversity
            
            **Methods:**
            - Cereal-legume combinations
            - Relay cropping
            - Strip intercropping
            - Alley cropping systems
            
            **Benefits:**
            - Improved total yield
            - Natural pest control
            - Enhanced biodiversity
            - Risk diversification
            """)
        
        with col2:
            st.metric(
                "Yield Increase",
                f"{lab_data['intercropping']['yield_increase']:.1f}%"
            )
            st.metric(
                "Biodiversity Index",
                f"{lab_data['intercropping']['biodiversity_index']:.2f}"
            )
            st.metric(
                "Pest Reduction",
                f"{lab_data['intercropping']['pest_reduction']:.0f}%"
            )
        
        # Crop combinations
        st.markdown("#### Successful Crop Combinations")
        combinations = pd.DataFrame({
            'Main Crop': ['Maize', 'Sorghum', 'Millet'],
            'Companion Crop': ['Cowpea', 'Groundnut', 'Pigeon pea'],
            'Yield Advantage (%)': [25, 30, 22]
        })
        st.dataframe(combinations, use_container_width=True, hide_index=True)
    
    elif intervention == "Water Harvesting":
        st.markdown("#### 💧 Water Harvesting")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown("""
            **Objective:** Capture and store rainwater for agricultural use
            
            **Methods:**
            - Rainwater collection systems
            - Ponds and reservoirs
            - Underground tanks
            - Contour bunds
            
            **Benefits:**
            - Increased water availability
            - Improved irrigation efficiency
            - Reduced runoff and erosion
            - Extended growing season
            """)
        
        with col2:
            st.metric(
                "Water Saved",
                f"{lab_data['water_harvesting']['water_saved']:.0f} m³"
            )
            st.metric(
                "Irrigation Efficiency",
                f"{lab_data['water_harvesting']['irrigation_efficiency']:.0f}%"
            )
            st.metric(
                "Crop Water Productivity",
                f"{lab_data['water_harvesting']['crop_water_productivity']:.2f}"
            )
        
        # Water balance
        st.markdown("#### Water Balance Analysis")
        water_data = {
            'Rainfall': 600,
            'Harvested': lab_data['water_harvesting']['water_saved'],
            'Irrigation Used': lab_data['water_harvesting']['water_saved'] * 0.85,
            'Stored': lab_data['water_harvesting']['water_saved'] * 0.15
        }
        fig = create_bar_chart(
            water_data,
            "Water Management (m³)",
            "Category",
            "Volume (m³)"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    else:  # Erosion Control
        st.markdown("#### 🛡️ Erosion Control")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown("""
            **Objective:** Prevent soil degradation and loss
            
            **Methods:**
            - Terracing on slopes
            - Vetiver grass barriers
            - Stone bunds
            - Vegetation cover
            
            **Benefits:**
            - Reduced soil loss
            - Improved land productivity
            - Enhanced water infiltration
            - Landscape stabilization
            """)
        
        with col2:
            st.metric(
                "Soil Loss Reduction",
                f"{lab_data['erosion_control']['soil_loss_reduction']:.0f}%"
            )
            st.metric(
                "Vegetation Cover",
                f"{lab_data['erosion_control']['vegetation_cover']:.0f}%"
            )
            st.metric(
                "Runoff Reduction",
                f"{lab_data['erosion_control']['runoff_reduction']:.0f}%"
            )
        
        # Before/After comparison
        st.markdown("#### Impact Assessment")
        before_after = pd.DataFrame({
            'Metric': ['Soil Loss (t/ha/yr)', 'Vegetation Cover (%)', 'Runoff (mm)'],
            'Before': [15, 30, 200],
            'After': [
                15 * (100 - lab_data['erosion_control']['soil_loss_reduction']) / 100,
                lab_data['erosion_control']['vegetation_cover'],
                200 * (100 - lab_data['erosion_control']['runoff_reduction']) / 100
            ]
        })
        
        fig = create_stacked_bar_chart(
            before_after,
            'Metric',
            ['Before', 'After'],
            "Before and After Comparison",
            "Value"
        )
        st.plotly_chart(fig, use_container_width=True)

with tab4:
    st.markdown("### Impact Analysis")
    
    # Overall impact summary
    st.markdown("#### Economic Impact")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # Calculate approximate income increase
        income_increase = (
            lab_data['soil_enrichment']['yield_increase'] + 
            lab_data['intercropping']['yield_increase']
        ) / 2 * 50  # $50 per 1% yield increase (example)
        
        st.metric(
            "Additional Income",
            f"${income_increase:.0f}",
            delta="per household/year",
            help="Estimated additional income from interventions"
        )
    
    with col2:
        roi = np.random.uniform(150, 250)
        st.metric(
            "Return on Investment",
            f"{roi:.0f}%",
            help="ROI over 3-year period"
        )
    
    with col3:
        farmers_reached = np.random.randint(200, 500)
        st.metric(
            "Farmers Reached",
            f"{farmers_reached}",
            help="Number of farmers adopting interventions"
        )
    
    st.markdown("---")
    
    # Environmental impact
    st.markdown("#### Environmental Impact")
    
    env_impact = pd.DataFrame({
        'Indicator': [
            'Carbon Sequestration (t CO2/ha)',
            'Water Saved (m³/ha)',
            'Soil Preserved (t/ha)',
            'Biodiversity Score'
        ],
        'Value': [
            2.5,
            lab_data['water_harvesting']['water_saved'] / 10,
            lab_data['erosion_control']['soil_loss_reduction'] / 10,
            lab_data['intercropping']['biodiversity_index'] * 100
        ]
    })
    
    fig = create_bar_chart(
        dict(zip(env_impact['Indicator'], env_impact['Value'])),
        "Environmental Benefits",
        "Indicator",
        "Value"
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Social impact
    st.markdown("#### Social Impact")
    
    social_metrics = {
        'Food Security': 85,
        'Women Empowerment': 72,
        'Knowledge Transfer': 90,
        'Community Cohesion': 78
    }
    
    fig = create_bar_chart(
        social_metrics,
        "Social Impact Indicators (Score 0-100)",
        "Indicator",
        "Score"
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Lessons learned
    with st.expander("💡 Key Lessons Learned"):
        st.markdown("""
        **Success Factors:**
        - Strong community participation and ownership
        - Integration of traditional and modern practices
        - Continuous monitoring and adaptive management
        - Gender-inclusive approach
        
        **Challenges:**
        - Initial investment costs
        - Need for sustained technical support
        - Climate variability impacts
        - Market access limitations
        
        **Recommendations:**
        - Scale up successful interventions
        - Establish farmer-to-farmer learning networks
        - Develop value chain linkages
        - Strengthen institutional support
        """)

# Footer
st.markdown("---")
st.success("""
**🎯 Next Steps:**
- Expand successful interventions to additional sites
- Document best practices and develop training materials
- Establish community-based monitoring systems
- Link farmers to markets and value chains
""")
