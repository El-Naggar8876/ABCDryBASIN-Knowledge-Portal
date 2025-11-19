"""
ABCDryBASIN Knowledge Portal
Main Streamlit Dashboard Application
"""

import streamlit as st
from modules.gee_auth import initialize_gee
from config.pilot_areas import get_pilot_area_list, get_pilot_area_info

# Page configuration
st.set_page_config(
    page_title="ABCDryBASIN Knowledge Portal",
    page_icon="🌍",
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

# Initialize Google Earth Engine
@st.cache_resource
def init_gee():
    """Initialize GEE with caching"""
    return initialize_gee()

# Main app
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
        st.image("https://via.placeholder.com/300x100.png?text=ABCDryBASIN+Logo", use_container_width=True)
        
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
        st.markdown("[Project Website](#) | [Support](#)")
    
    # Main content area
    st.markdown("### Welcome to the ABCDryBASIN Knowledge Portal")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="Pilot Areas",
            value="7",
            delta="Countries"
        )
    
    with col2:
        st.metric(
            label="Data Layers",
            value="15+",
            delta="GEE Datasets"
        )
    
    with col3:
        st.metric(
            label="Living Labs",
            value="14",
            delta="Demo Sites"
        )
    
    with col4:
        st.metric(
            label="Indicators",
            value="20+",
            delta="Metrics"
        )
    
    st.markdown("---")
    
    # Introduction
    st.markdown("""
    #### 🎯 Project Overview
    
    The ABCDryBASIN project aims to build drought resilience in dry basin areas through:
    
    - **Smart Tools**: Integration of indigenous knowledge with modern technology
    - **Living Labs**: Demonstration of climate-smart interventions (soil enrichment, intercropping, 
      water harvesting, erosion control)
    - **Stakeholder Engagement**: Participatory approaches involving local communities
    - **Knowledge Sharing**: Dissemination of results through multiple channels
    
    #### 🗺️ Pilot Areas
    
    The project operates in **seven countries** across Africa and the Middle East:
    Egypt, Ethiopia, Jordan, Lebanon, Nigeria, Tunisia, and Yemen.
    
    #### 🚀 Getting Started
    
    Use the **sidebar** to select a pilot area, then navigate through the pages using the menu above:
    
    1. **📊 Data Explorer** - Interactive maps and temporal analysis
    2. **💰 Socioeconomic Analysis** - Survey data and vulnerability indices
    3. **🌱 Living Labs** - Intervention results and best practices
    4. **👥 Stakeholder Participation** - LWGG activities and SWOT analysis
    5. **📢 Dissemination** - Outputs, reports, and resources
    """)
    
    # Info box
    st.markdown("""
    <div class="info-box">
        <strong>💡 Tip:</strong> Start by exploring the Data Explorer to visualize geospatial data 
        and drought indices for your selected pilot area. Use the date range slider to analyze temporal trends.
    </div>
    """, unsafe_allow_html=True)
    
    # Quick links
    st.markdown("### 🔗 Quick Links")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        **📊 Data & Analysis**
        - Drought Indices
        - Climate Data
        - Thematic Maps
        """)
    
    with col2:
        st.markdown("""
        **🌱 Living Labs**
        - Soil Enrichment
        - Intercropping
        - Water Harvesting
        """)
    
    with col3:
        st.markdown("""
        **📚 Resources**
        - Reports & Publications
        - Videos & Blogs
        - Capitalization Plan
        """)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; padding: 1rem;">
        <small>ABCDryBASIN Knowledge Portal © 2025 | Powered by Google Earth Engine & Streamlit</small>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
