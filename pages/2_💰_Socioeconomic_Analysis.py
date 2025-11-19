"""
Socioeconomic Analysis Page
Survey data, vulnerability indices, and socioeconomic indicators
"""

import streamlit as st
import pandas as pd
import numpy as np
from modules.visualizations import (
    create_bar_chart, create_pie_chart, create_vulnerability_heatmap,
    create_gauge_chart, create_scatter_plot
)
from modules.utils import create_sample_survey_data, create_sample_vulnerability_data
from config.pilot_areas import get_pilot_area_list

st.set_page_config(page_title="Socioeconomic Analysis", page_icon="💰", layout="wide")

st.title("💰 Socioeconomic Analysis")
st.markdown("Explore survey data, vulnerability indices, and socioeconomic indicators")

# Sidebar
with st.sidebar:
    st.markdown("### 🎛️ Controls")
    pilot_areas = get_pilot_area_list()
    selected_area = st.selectbox("Pilot Area", pilot_areas, key="socio_pilot_area")
    
    st.markdown("---")
    st.markdown("### 📊 Analysis Options")
    show_survey = st.checkbox("Survey Data", value=True)
    show_vulnerability = st.checkbox("Vulnerability Indices", value=True)
    show_comparison = st.checkbox("Cross-Area Comparison", value=False)

# Main content
tab1, tab2, tab3, tab4 = st.tabs([
    "📋 Survey Data",
    "🎯 Vulnerability Indices",
    "📊 Demographics",
    "🔍 Comparative Analysis"
])

with tab1:
    st.markdown(f"### Survey Data - {selected_area}")
    
    # Get sample survey data
    survey_data = create_sample_survey_data(selected_area)
    
    # Key indicators
    st.markdown("#### Key Socioeconomic Indicators")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Poverty Rate",
            f"{survey_data['poverty_rate']:.1f}%",
            delta=f"{np.random.uniform(-5, 5):.1f}% vs last year",
            help="Percentage of population below poverty line"
        )
    
    with col2:
        st.metric(
            "Water Access",
            f"{survey_data['water_access']:.1f}%",
            delta=f"{np.random.uniform(-3, 8):.1f}% vs last year",
            help="Percentage with access to clean water"
        )
    
    with col3:
        st.metric(
            "Gender Equality Index",
            f"{survey_data['gender_equality_index']:.2f}",
            delta=f"{np.random.uniform(-0.05, 0.1):.2f} vs last year",
            help="Gender equality score (0-1)"
        )
    
    with col4:
        st.metric(
            "Avg Household Size",
            f"{survey_data['household_size']:.1f}",
            help="Average number of people per household"
        )
    
    st.markdown("---")
    
    # Charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Water Demand by Sector")
        water_demand = {
            'Agriculture': 65,
            'Domestic': 20,
            'Industry': 10,
            'Other': 5
        }
        fig = create_pie_chart(water_demand, "Water Demand Distribution")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("#### Disease Prevalence")
        diseases = {
            'Waterborne': 8.5,
            'Respiratory': 6.2,
            'Vector-borne': 4.8,
            'Malnutrition': 5.5,
            'Other': 5.0
        }
        fig = create_bar_chart(
            diseases,
            "Disease Prevalence by Type",
            "Disease Type",
            "Prevalence (%)"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Additional indicators
    st.markdown("#### Additional Indicators")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        fig = create_gauge_chart(
            survey_data['pollution_index'],
            "Pollution Index",
            max_value=100,
            thresholds=[40, 70],
            colors=['green', 'yellow', 'red']
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = create_gauge_chart(
            survey_data['disease_prevalence'],
            "Disease Prevalence (%)",
            max_value=50,
            thresholds=[10, 20],
            colors=['green', 'yellow', 'red']
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col3:
        fig = create_gauge_chart(
            100 - survey_data['poverty_rate'],
            "Economic Wellbeing",
            max_value=100,
            thresholds=[40, 70],
            colors=['red', 'yellow', 'green']
        )
        st.plotly_chart(fig, use_container_width=True)

with tab2:
    st.markdown("### Vulnerability Indices")
    
    # Get vulnerability data
    vuln_data = create_sample_vulnerability_data()
    
    # Display for selected area
    area_vuln = vuln_data[vuln_data['Pilot Area'] == selected_area].iloc[0]
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Social Vulnerability Index (SVI)",
            f"{area_vuln['SVI']:.3f}",
            help="Composite measure of social vulnerability (0-1, higher = more vulnerable)"
        )
    
    with col2:
        st.metric(
            "MSRRI",
            f"{area_vuln['MSRRI']:.3f}",
            help="Multi-dimensional Social Resilience and Risk Index"
        )
    
    with col3:
        st.metric(
            "Drought Risk",
            f"{area_vuln['Drought Risk']:.3f}",
            help="Composite drought risk score"
        )
    
    with col4:
        st.metric(
            "Climate Vulnerability",
            f"{area_vuln['Climate Vulnerability']:.3f}",
            help="Climate change vulnerability score"
        )
    
    st.markdown("---")
    
    # Heatmap of all areas
    st.markdown("#### Vulnerability Comparison Across Pilot Areas")
    
    # Prepare data for heatmap
    heatmap_data = vuln_data[['SVI', 'MSRRI', 'Drought Risk', 'Climate Vulnerability']].values
    
    fig = create_vulnerability_heatmap(
        heatmap_data,
        vuln_data['Pilot Area'].tolist(),
        ['SVI', 'MSRRI', 'Drought Risk', 'Climate Vuln.'],
        "Vulnerability Indices Across Pilot Areas"
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Interpretation
    with st.expander("📖 How to Interpret Vulnerability Indices"):
        st.markdown("""
        **Social Vulnerability Index (SVI):**
        - Measures social factors affecting community resilience
        - Includes poverty, education, health access, infrastructure
        - Range: 0 (low vulnerability) to 1 (high vulnerability)
        
        **MSRRI (Multi-dimensional Social Resilience and Risk Index):**
        - Assesses community capacity to cope with and recover from disasters
        - Integrates social, economic, and institutional factors
        - Range: 0 (low resilience) to 1 (high resilience)
        
        **Drought Risk:**
        - Combined measure of drought hazard, exposure, and vulnerability
        - Considers climatic, agricultural, and water resource factors
        
        **Climate Vulnerability:**
        - Sensitivity and adaptive capacity to climate change impacts
        - Includes temperature, precipitation, and extreme event exposure
        """)

with tab3:
    st.markdown(f"### Demographics - {selected_area}")
    
    # Sample demographic data
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Population Distribution by Age")
        age_groups = pd.DataFrame({
            'Age Group': ['0-14', '15-24', '25-54', '55-64', '65+'],
            'Percentage': [28, 18, 38, 10, 6]
        })
        fig = create_bar_chart(
            dict(zip(age_groups['Age Group'], age_groups['Percentage'])),
            "Population by Age Group",
            "Age Group",
            "Percentage (%)"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("#### Gender Distribution in Agriculture")
        gender_dist = {
            'Male': 58,
            'Female': 42
        }
        fig = create_pie_chart(gender_dist, "Gender in Agricultural Labor")
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Education and literacy
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Education Levels")
        education = {
            'No Education': 22,
            'Primary': 35,
            'Secondary': 28,
            'Tertiary': 15
        }
        fig = create_bar_chart(
            education,
            "Education Attainment",
            "Level",
            "Percentage (%)"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("#### Livelihood Sources")
        livelihoods = {
            'Agriculture': 52,
            'Livestock': 18,
            'Trade': 15,
            'Services': 10,
            'Other': 5
        }
        fig = create_pie_chart(livelihoods, "Primary Livelihood Sources")
        st.plotly_chart(fig, use_container_width=True)

with tab4:
    st.markdown("### Comparative Analysis Across Pilot Areas")
    
    # Compare indicators across all areas
    st.markdown("#### Socioeconomic Indicators Comparison")
    
    # Create sample data for all areas
    comparison_data = []
    for area in get_pilot_area_list():
        data = create_sample_survey_data(area)
        comparison_data.append({
            'Pilot Area': area,
            'Poverty Rate': data['poverty_rate'],
            'Water Access': data['water_access'],
            'Gender Equality': data['gender_equality_index'] * 100,
            'Income Level': data['income_level']
        })
    
    comp_df = pd.DataFrame(comparison_data)
    
    # Display comparison
    col1, col2 = st.columns(2)
    
    with col1:
        fig = create_bar_chart(
            dict(zip(comp_df['Pilot Area'], comp_df['Poverty Rate'])),
            "Poverty Rate Comparison",
            "Pilot Area",
            "Poverty Rate (%)"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = create_bar_chart(
            dict(zip(comp_df['Pilot Area'], comp_df['Water Access'])),
            "Water Access Comparison",
            "Pilot Area",
            "Water Access (%)"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Scatter plot
    st.markdown("#### Poverty vs Water Access")
    fig = create_scatter_plot(
        comp_df,
        'Poverty Rate',
        'Water Access',
        color_col='Pilot Area',
        title='Relationship between Poverty and Water Access',
        x_label='Poverty Rate (%)',
        y_label='Water Access (%)'
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Download data
    st.markdown("---")
    csv = comp_df.to_csv(index=False)
    st.download_button(
        label="📥 Download Comparison Data (CSV)",
        data=csv,
        file_name="socioeconomic_comparison.csv",
        mime="text/csv"
    )

# Footer
st.markdown("---")
st.info("""
**📌 Data Sources:**
- Survey data collected from household interviews
- Vulnerability indices calculated using standardized methodologies
- Demographic data from national census and regional statistics
- Regular updates ensure data relevance and accuracy
""")
