"""
Stakeholder Participation Page
LWGG activities, SWOT analysis, and participatory approaches
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from modules.utils import create_sample_swot_data
from modules.visualizations import create_bar_chart, create_pie_chart
from config.pilot_areas import get_pilot_area_list

st.set_page_config(page_title="Stakeholder Participation", page_icon="👥", layout="wide")

st.title("👥 Stakeholder Participation")
st.markdown("Explore stakeholder engagement, LWGG activities, and SWOT analysis")

# Sidebar
with st.sidebar:
    st.markdown("### 🎛️ Controls")
    pilot_areas = get_pilot_area_list()
    selected_area = st.selectbox("Pilot Area", pilot_areas, key="stakeholder_area")
    
    st.markdown("---")
    st.markdown("### 📊 View Options")
    show_lwgg = st.checkbox("LWGG Activities", value=True)
    show_swot = st.checkbox("SWOT Analysis", value=True)
    show_participation = st.checkbox("Participation Metrics", value=True)

# Main content
tab1, tab2, tab3, tab4 = st.tabs([
    "👥 LWGG Activities",
    "🎯 SWOT Analysis",
    "📊 Participation Metrics",
    "🤝 Stakeholder Mapping"
])

with tab1:
    st.markdown(f"### Local Water Governance Groups (LWGG) - {selected_area}")
    
    st.markdown("""
    Local Water Governance Groups (LWGG) are community-based organizations that facilitate 
    participatory water management and drought resilience planning.
    """)
    
    # LWGG metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Active LWGGs",
            "3",
            help="Number of active water governance groups"
        )
    
    with col2:
        st.metric(
            "Total Members",
            "156",
            delta="+12 this year",
            help="Total LWGG membership"
        )
    
    with col3:
        st.metric(
            "Women Participation",
            "45%",
            delta="+8% increase",
            help="Percentage of women in LWGGs"
        )
    
    with col4:
        st.metric(
            "Meetings Held",
            "24",
            delta="last 12 months",
            help="LWGG meetings conducted"
        )
    
    st.markdown("---")
    
    # Activities overview
    st.markdown("#### LWGG Activities Overview")
    
    activities = pd.DataFrame({
        'Activity': [
            'Water Management Planning',
            'Conflict Resolution',
            'Resource Monitoring',
            'Capacity Building',
            'Policy Advocacy',
            'Knowledge Sharing'
        ],
        'Frequency': [12, 8, 24, 6, 4, 10],
        'Participants (avg)': [25, 15, 10, 40, 8, 30],
        'Impact Score': [4.5, 4.2, 4.8, 4.7, 3.9, 4.6]
    })
    
    st.dataframe(activities, use_container_width=True, hide_index=True)
    
    # Activity distribution
    col1, col2 = st.columns(2)
    
    with col1:
        fig = create_pie_chart(
            dict(zip(activities['Activity'], activities['Frequency'])),
            "Activity Distribution (by frequency)"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = create_bar_chart(
            dict(zip(activities['Activity'], activities['Impact Score'])),
            "Activity Impact Assessment",
            "Activity",
            "Impact Score (1-5)"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Success stories
    st.markdown("---")
    st.markdown("#### 🌟 Success Stories")
    
    with st.expander("📖 Community-Led Water Harvesting Initiative"):
        st.markdown("""
        **Background:** Water scarcity was a major challenge affecting crop production.
        
        **LWGG Action:**
        - Conducted participatory water resource assessment
        - Identified suitable sites for water harvesting structures
        - Mobilized community contributions (labor and local materials)
        - Coordinated with local government for technical support
        
        **Results:**
        - 5 water harvesting ponds constructed
        - 80 households benefited
        - 30% increase in irrigated area
        - Improved dry season vegetable production
        
        **Key Learning:** Community ownership and inclusive decision-making were critical success factors.
        """)
    
    with st.expander("📖 Women's Leadership in Water Management"):
        st.markdown("""
        **Background:** Women were underrepresented in water management decisions despite being primary water users.
        
        **LWGG Action:**
        - Implemented gender quota (minimum 40% women representation)
        - Provided leadership training for women members
        - Created women-only discussion spaces
        - Advocated for women's land and water rights
        
        **Results:**
        - Women representation increased from 20% to 45%
        - 3 women elected to leadership positions
        - Women-led initiatives on household water management
        - Improved attention to domestic water needs
        
        **Key Learning:** Intentional gender mainstreaming requires both structural changes and capacity building.
        """)

with tab2:
    st.markdown(f"### SWOT Analysis - {selected_area}")
    
    st.markdown("""
    Strategic analysis of **Strengths, Weaknesses, Opportunities, and Threats** 
    for drought resilience in the pilot area.
    """)
    
    # Get SWOT data
    swot_data = create_sample_swot_data(selected_area)
    
    # Display SWOT matrix
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### ✅ Strengths")
        st.success("\n".join([f"• {item}" for item in swot_data['Strengths']]))
        
        st.markdown("#### ⚠️ Weaknesses")
        st.warning("\n".join([f"• {item}" for item in swot_data['Weaknesses']]))
    
    with col2:
        st.markdown("#### 🌟 Opportunities")
        st.info("\n".join([f"• {item}" for item in swot_data['Opportunities']]))
        
        st.markdown("#### ⚡ Threats")
        st.error("\n".join([f"• {item}" for item in swot_data['Threats']]))
    
    st.markdown("---")
    
    # SWOT matrix visualization
    st.markdown("#### SWOT Matrix Visualization")
    
    # Create a visual SWOT matrix
    fig = go.Figure()
    
    # Add quadrants
    fig.add_shape(type="rect", x0=0, y0=0, x1=1, y1=1, 
                  fillcolor="lightgreen", opacity=0.3, line_width=2)
    fig.add_shape(type="rect", x0=1, y0=0, x1=2, y1=1, 
                  fillcolor="lightyellow", opacity=0.3, line_width=2)
    fig.add_shape(type="rect", x0=0, y0=1, x1=1, y1=2, 
                  fillcolor="lightblue", opacity=0.3, line_width=2)
    fig.add_shape(type="rect", x0=1, y0=1, x1=2, y1=2, 
                  fillcolor="lightcoral", opacity=0.3, line_width=2)
    
    # Add labels
    fig.add_annotation(x=0.5, y=0.5, text="<b>STRENGTHS</b>", showarrow=False, font=dict(size=16))
    fig.add_annotation(x=1.5, y=0.5, text="<b>WEAKNESSES</b>", showarrow=False, font=dict(size=16))
    fig.add_annotation(x=0.5, y=1.5, text="<b>OPPORTUNITIES</b>", showarrow=False, font=dict(size=16))
    fig.add_annotation(x=1.5, y=1.5, text="<b>THREATS</b>", showarrow=False, font=dict(size=16))
    
    # Add axis labels
    fig.add_annotation(x=1, y=-0.2, text="<i>Internal Factors →</i>", showarrow=False)
    fig.add_annotation(x=-0.2, y=1, text="<i>External Factors ↑</i>", showarrow=False, textangle=-90)
    
    fig.update_xaxes(range=[-0.3, 2.3], showticklabels=False, showgrid=False)
    fig.update_yaxes(range=[-0.3, 2.3], showticklabels=False, showgrid=False)
    fig.update_layout(
        title="SWOT Analysis Matrix",
        height=500,
        template='plotly_white',
        showlegend=False
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Strategic recommendations
    st.markdown("---")
    st.markdown("#### 💡 Strategic Recommendations")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**SO Strategies (Strength-Opportunity)**")
        st.markdown("""
        - Leverage local knowledge to adopt new technologies
        - Use community networks for scaling interventions
        - Capitalize on government support for capacity building
        """)
        
        st.markdown("**WO Strategies (Weakness-Opportunity)**")
        st.markdown("""
        - Seek external funding to address resource gaps
        - Engage in partnerships for technical capacity
        - Use policy windows to strengthen institutions
        """)
    
    with col2:
        st.markdown("**ST Strategies (Strength-Threat)**")
        st.markdown("""
        - Build on social capital to enhance climate resilience
        - Use traditional knowledge for adaptation
        - Strengthen community organization against external shocks
        """)
        
        st.markdown("**WT Strategies (Weakness-Threat)**")
        st.markdown("""
        - Develop contingency plans for climate extremes
        - Diversify livelihoods to reduce vulnerability
        - Invest in infrastructure to reduce climate exposure
        """)

with tab3:
    st.markdown("### Participation Metrics")
    
    # Participation statistics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Total Participants",
            "2,340",
            delta="+18% vs last year",
            help="Total number of stakeholders engaged"
        )
    
    with col2:
        st.metric(
            "Community Meetings",
            "48",
            delta="+6 vs last year",
            help="Participatory meetings conducted"
        )
    
    with col3:
        st.metric(
            "Feedback Received",
            "856",
            help="Stakeholder feedback and suggestions"
        )
    
    with col4:
        st.metric(
            "Satisfaction Rate",
            "87%",
            delta="+5% improvement",
            help="Stakeholder satisfaction score"
        )
    
    st.markdown("---")
    
    # Participation by stakeholder group
    st.markdown("#### Participation by Stakeholder Group")
    
    col1, col2 = st.columns(2)
    
    with col1:
        stakeholder_groups = {
            'Farmers': 1250,
            'Women Groups': 480,
            'Youth': 320,
            'Local Government': 85,
            'NGOs': 105,
            'Research/Academia': 60,
            'Private Sector': 40
        }
        fig = create_pie_chart(stakeholder_groups, "Stakeholder Participation Distribution")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        engagement_methods = {
            'Community Meetings': 35,
            'Focus Group Discussions': 18,
            'Workshops': 12,
            'Field Visits': 15,
            'Surveys': 10,
            'Radio Programs': 6,
            'WhatsApp Groups': 4
        }
        fig = create_bar_chart(
            engagement_methods,
            "Engagement Methods Used (%)",
            "Method",
            "Percentage"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Participation trends
    st.markdown("#### Participation Trends Over Time")
    
    trend_data = pd.DataFrame({
        'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                  'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
        'Meetings': [3, 4, 5, 4, 6, 5, 4, 5, 6, 4, 3, 3],
        'Participants': [180, 195, 220, 185, 240, 210, 190, 205, 235, 195, 175, 170]
    })
    
    from modules.visualizations import create_multi_line_chart
    fig = create_multi_line_chart(
        trend_data,
        'Month',
        ['Meetings', 'Participants'],
        "Stakeholder Engagement Trends (2024)",
        "Count"
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Feedback themes
    st.markdown("---")
    st.markdown("#### 💬 Common Feedback Themes")
    
    feedback_themes = pd.DataFrame({
        'Theme': [
            'Need for more water infrastructure',
            'Request for agricultural inputs',
            'Training on climate-smart practices',
            'Market access support',
            'Conflict resolution mechanisms',
            'Financial services access'
        ],
        'Frequency': [145, 128, 167, 98, 67, 85],
        'Priority': ['High', 'High', 'High', 'Medium', 'Medium', 'Medium']
    })
    
    st.dataframe(feedback_themes, use_container_width=True, hide_index=True)

with tab4:
    st.markdown("### Stakeholder Mapping")
    
    st.markdown("""
    Stakeholder mapping helps identify key actors, their interests, and influence 
    in drought resilience initiatives.
    """)
    
    # Stakeholder matrix
    st.markdown("#### Power-Interest Matrix")
    
    # Sample stakeholder data
    stakeholders = {
        'National Government': {'power': 9, 'interest': 7, 'category': 'Key Player'},
        'Local Government': {'power': 7, 'interest': 9, 'category': 'Key Player'},
        'Community Leaders': {'power': 6, 'interest': 9, 'category': 'Key Player'},
        'Farmers': {'power': 4, 'interest': 10, 'category': 'Keep Informed'},
        'Women Groups': {'power': 3, 'interest': 9, 'category': 'Keep Informed'},
        'Youth Groups': {'power': 3, 'interest': 7, 'category': 'Keep Informed'},
        'NGOs': {'power': 5, 'interest': 8, 'category': 'Key Player'},
        'Research Institutions': {'power': 4, 'interest': 6, 'category': 'Keep Informed'},
        'Private Sector': {'power': 6, 'interest': 5, 'category': 'Keep Satisfied'},
        'Media': {'power': 5, 'interest': 4, 'category': 'Keep Satisfied'},
        'Donors': {'power': 8, 'interest': 6, 'category': 'Key Player'}
    }
    
    # Create scatter plot
    fig = go.Figure()
    
    colors = {
        'Key Player': '#2E86AB',
        'Keep Satisfied': '#A23B72',
        'Keep Informed': '#F18F01',
        'Monitor': '#C73E1D'
    }
    
    for name, data in stakeholders.items():
        fig.add_trace(go.Scatter(
            x=[data['interest']],
            y=[data['power']],
            mode='markers+text',
            name=data['category'],
            text=[name],
            textposition='top center',
            marker=dict(size=15, color=colors[data['category']]),
            showlegend=False
        ))
    
    # Add quadrant lines
    fig.add_hline(y=5.5, line_dash="dash", line_color="gray")
    fig.add_vline(x=5.5, line_dash="dash", line_color="gray")
    
    # Add quadrant labels
    fig.add_annotation(x=8, y=9, text="<b>KEY PLAYERS</b><br>(High Power, High Interest)", 
                      showarrow=False, bgcolor="rgba(46,134,171,0.2)")
    fig.add_annotation(x=3, y=9, text="<b>KEEP SATISFIED</b><br>(High Power, Low Interest)", 
                      showarrow=False, bgcolor="rgba(162,59,114,0.2)")
    fig.add_annotation(x=8, y=2, text="<b>KEEP INFORMED</b><br>(Low Power, High Interest)", 
                      showarrow=False, bgcolor="rgba(241,143,1,0.2)")
    fig.add_annotation(x=3, y=2, text="<b>MONITOR</b><br>(Low Power, Low Interest)", 
                      showarrow=False, bgcolor="rgba(199,62,29,0.2)")
    
    fig.update_layout(
        title="Stakeholder Power-Interest Matrix",
        xaxis_title="Interest Level",
        yaxis_title="Power/Influence Level",
        xaxis=dict(range=[0, 11]),
        yaxis=dict(range=[0, 11]),
        height=600,
        template='plotly_white'
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Engagement strategies
    st.markdown("---")
    st.markdown("#### 🎯 Stakeholder Engagement Strategies")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Key Players (High Power, High Interest)**")
        st.markdown("""
        - Regular consultation and collaboration
        - Joint decision-making processes
        - Co-design and co-implementation
        - Priority communication channels
        
        *Examples: Local government, community leaders, NGOs*
        """)
        
        st.markdown("**Keep Informed (Low Power, High Interest)**")
        st.markdown("""
        - Regular information sharing
        - Consultation for feedback
        - Capacity building opportunities
        - Representation in governance structures
        
        *Examples: Farmers, women groups, youth*
        """)
    
    with col2:
        st.markdown("**Keep Satisfied (High Power, Low Interest)**")
        st.markdown("""
        - Periodic updates on progress
        - Highlight alignment with their interests
        - Involvement in key milestones
        - Resource mobilization
        
        *Examples: Private sector, donors*
        """)
        
        st.markdown("**Monitor (Low Power, Low Interest)**")
        st.markdown("""
        - General information sharing
        - Monitor for changing interests
        - Minimal resource investment
        - Opportunistic engagement
        
        *Examples: General public, peripheral organizations*
        """)

# Footer
st.markdown("---")
st.info("""
**🔑 Key Principles of Stakeholder Participation:**
- **Inclusivity**: Ensure representation of all groups, especially marginalized communities
- **Transparency**: Open and honest communication about processes and decisions
- **Accountability**: Clear responsibilities and mechanisms for feedback
- **Empowerment**: Build capacity and enable meaningful participation
- **Continuity**: Sustained engagement beyond project cycles
""")
