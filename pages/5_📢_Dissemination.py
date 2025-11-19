"""
Dissemination Page
Project outputs, reports, videos, blogs, and resources
"""

import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="Dissemination", page_icon="📢", layout="wide")

st.title("📢 Knowledge Dissemination")
st.markdown("Access project outputs, reports, videos, blogs, and resources")

# Sidebar
with st.sidebar:
    st.markdown("### 🔍 Filter Resources")
    
    resource_type = st.multiselect(
        "Resource Type",
        ["All", "Reports", "Videos", "Blogs", "Publications", "Training Materials", "Policy Briefs"],
        default=["All"]
    )
    
    date_filter = st.selectbox(
        "Time Period",
        ["All Time", "Last Month", "Last 3 Months", "Last Year", "2024", "2023"]
    )
    
    st.markdown("---")
    st.markdown("### 📊 Statistics")
    st.metric("Total Resources", "247")
    st.metric("Downloads", "12,450")
    st.metric("Views", "45,380")

# Main content
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📄 Reports & Publications",
    "🎥 Videos",
    "📝 Blogs & Articles",
    "📚 Training Materials",
    "🎯 Capitalization Plan"
])

with tab1:
    st.markdown("### Reports & Publications")
    
    # Featured report
    st.markdown("#### 🌟 Featured Report")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.image("https://via.placeholder.com/300x400.png?text=Annual+Report+2024", 
                use_container_width=True)
    
    with col2:
        st.markdown("### ABCDryBASIN Annual Report 2024")
        st.markdown("**Published:** November 2024")
        st.markdown("""
        Comprehensive overview of project activities, results, and impacts across all pilot areas. 
        Includes Living Lab results, stakeholder engagement outcomes, and lessons learned.
        
        **Highlights:**
        - 14 Living Lab sites established
        - 2,340 stakeholders engaged
        - 25-35% yield increases demonstrated
        - Policy recommendations for 7 countries
        """)
        
        col_a, col_b = st.columns(2)
        with col_a:
            st.button("📥 Download PDF", key="annual_report", use_container_width=True)
        with col_b:
            st.button("👁️ View Online", key="view_annual", use_container_width=True)
    
    st.markdown("---")
    
    # Reports list
    st.markdown("#### 📚 All Reports & Publications")
    
    reports = pd.DataFrame({
        'Title': [
            'Technical Report: Soil Enrichment Interventions',
            'Policy Brief: Water Governance in Drylands',
            'Research Paper: Climate-Smart Agriculture Adoption',
            'Baseline Survey Report 2023',
            'Mid-term Evaluation Report',
            'Drought Vulnerability Assessment',
            'Best Practices Compendium',
            'Gender Analysis Report'
        ],
        'Type': [
            'Technical Report',
            'Policy Brief',
            'Research Paper',
            'Survey Report',
            'Evaluation',
            'Assessment',
            'Best Practices',
            'Analysis'
        ],
        'Date': [
            '2024-10-15',
            '2024-09-20',
            '2024-08-10',
            '2023-12-15',
            '2024-06-30',
            '2024-05-12',
            '2024-07-25',
            '2024-04-18'
        ],
        'Downloads': [234, 567, 189, 445, 312, 278, 523, 298]
    })
    
    # Add download buttons
    for idx, row in reports.iterrows():
        with st.expander(f"{row['Title']} - {row['Type']} ({row['Date']})"):
            col1, col2, col3 = st.columns([2, 1, 1])
            with col1:
                st.markdown(f"**Type:** {row['Type']}")
                st.markdown(f"**Published:** {row['Date']}")
                st.markdown(f"**Downloads:** {row['Downloads']}")
            with col2:
                st.button("📥 Download", key=f"download_{idx}", use_container_width=True)
            with col3:
                st.button("👁️ Preview", key=f"preview_{idx}", use_container_width=True)

with tab2:
    st.markdown("### Videos & Multimedia")
    
    st.markdown("""
    Visual documentation of project activities, interviews with stakeholders, 
    and demonstrations of Living Lab interventions.
    """)
    
    # Video categories
    video_categories = st.radio(
        "Select Category",
        ["All Videos", "Living Labs", "Stakeholder Interviews", "Training", "Events"],
        horizontal=True
    )
    
    st.markdown("---")
    
    # Video gallery (3 columns)
    videos = [
        {
            'title': 'Living Lab Success Story - Egypt',
            'description': 'Farmers share their experience with soil enrichment',
            'duration': '5:32',
            'views': 1234,
            'date': '2024-10-01'
        },
        {
            'title': 'Water Harvesting Demonstration',
            'description': 'Step-by-step guide to rainwater harvesting',
            'duration': '8:15',
            'views': 2156,
            'date': '2024-09-15'
        },
        {
            'title': 'Women in Agriculture - Jordan',
            'description': 'Empowering women through intercropping',
            'duration': '6:45',
            'views': 987,
            'date': '2024-08-20'
        },
        {
            'title': 'LWGG Community Meeting',
            'description': 'Participatory water management planning',
            'duration': '12:20',
            'views': 756,
            'date': '2024-07-10'
        },
        {
            'title': 'Erosion Control Techniques',
            'description': 'Terracing and vetiver grass installation',
            'duration': '7:30',
            'views': 1543,
            'date': '2024-06-25'
        },
        {
            'title': 'Annual Project Workshop 2024',
            'description': 'Stakeholder workshop highlights',
            'duration': '15:45',
            'views': 892,
            'date': '2024-11-05'
        }
    ]
    
    # Display videos in grid
    cols = st.columns(3)
    for idx, video in enumerate(videos):
        with cols[idx % 3]:
            st.image(f"https://via.placeholder.com/400x225.png?text={video['title'][:20]}", 
                    use_container_width=True)
            st.markdown(f"**{video['title']}**")
            st.caption(video['description'])
            st.markdown(f"⏱️ {video['duration']} | 👁️ {video['views']} views")
            st.button("▶️ Watch", key=f"video_{idx}", use_container_width=True)
    
    st.markdown("---")
    
    # YouTube playlist
    st.markdown("#### 📺 Full Playlist")
    st.info("Visit our [YouTube Channel](#) for the complete video library")

with tab3:
    st.markdown("### Blogs & Articles")
    
    st.markdown("Insights, experiences, and lessons learned from the field")
    
    # Blog posts
    blogs = [
        {
            'title': 'Indigenous Knowledge Meets Modern Science: A Winning Combination',
            'author': 'Dr. Sarah Ahmed',
            'date': '2024-11-10',
            'category': 'Innovation',
            'excerpt': 'How traditional water management practices are being integrated with satellite data and modern technology to build drought resilience...',
            'reading_time': '5 min read'
        },
        {
            'title': 'Empowering Women Through Climate-Smart Agriculture',
            'author': 'Fatima Hassan',
            'date': '2024-10-28',
            'category': 'Gender',
            'excerpt': 'Stories from women farmers who are leading the adoption of intercropping and organic farming techniques in their communities...',
            'reading_time': '4 min read'
        },
        {
            'title': 'From Crisis to Opportunity: Youth Engagement in Drought Resilience',
            'author': 'Mohammed Ali',
            'date': '2024-10-15',
            'category': 'Youth',
            'excerpt': 'Young innovators are using mobile technology and social media to share climate information and market prices with farming communities...',
            'reading_time': '6 min read'
        },
        {
            'title': 'Water Governance in Times of Scarcity',
            'author': 'Prof. James Omondi',
            'date': '2024-09-30',
            'category': 'Governance',
            'excerpt': 'Analysis of how Local Water Governance Groups are transforming water management and conflict resolution in dry areas...',
            'reading_time': '7 min read'
        },
        {
            'title': 'The Economics of Soil Enrichment: ROI Analysis',
            'author': 'Dr. Amira Benali',
            'date': '2024-09-12',
            'category': 'Economics',
            'excerpt': 'Detailed cost-benefit analysis showing that soil enrichment interventions pay for themselves within 2-3 years...',
            'reading_time': '8 min read'
        }
    ]
    
    for blog in blogs:
        st.markdown(f"### {blog['title']}")
        st.markdown(f"*By {blog['author']} | {blog['date']} | {blog['category']} | {blog['reading_time']}*")
        st.markdown(blog['excerpt'])
        
        col1, col2, col3 = st.columns([1, 1, 3])
        with col1:
            st.button("📖 Read More", key=f"blog_{blog['title'][:10]}")
        with col2:
            st.button("🔗 Share", key=f"share_{blog['title'][:10]}")
        
        st.markdown("---")
    
    # Newsletter subscription
    st.markdown("### 📬 Subscribe to Our Newsletter")
    col1, col2 = st.columns([3, 1])
    with col1:
        st.text_input("Enter your email address", key="newsletter_email")
    with col2:
        st.button("Subscribe", type="primary", use_container_width=True)

with tab4:
    st.markdown("### Training Materials")
    
    st.markdown("""
    Educational resources for farmers, extension agents, and stakeholders
    """)
    
    # Training material categories
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### 🎓 Farmer Training Guides")
        
        farmer_guides = [
            "Soil Enrichment Techniques Manual",
            "Intercropping Best Practices Guide",
            "Water Harvesting Installation Guide",
            "Erosion Control Methods Handbook",
            "Climate-Smart Agriculture Basics",
            "Pest and Disease Management"
        ]
        
        for guide in farmer_guides:
            col_a, col_b = st.columns([3, 1])
            with col_a:
                st.markdown(f"📄 {guide}")
            with col_b:
                st.button("⬇️", key=f"farmer_{guide}", help="Download")
    
    with col2:
        st.markdown("#### 👨‍🏫 Extension Agent Resources")
        
        extension_resources = [
            "Facilitation Guide for Community Meetings",
            "Participatory Rural Appraisal Tools",
            "Gender-Sensitive Extension Methods",
            "Monitoring and Evaluation Toolkit",
            "Farmer Field School Curriculum",
            "Communication for Behavior Change"
        ]
        
        for resource in extension_resources:
            col_a, col_b = st.columns([3, 1])
            with col_a:
                st.markdown(f"📄 {resource}")
            with col_b:
                st.button("⬇️", key=f"ext_{resource}", help="Download")
    
    st.markdown("---")
    
    # Webinar recordings
    st.markdown("#### 🎥 Webinar Recordings")
    
    webinars = pd.DataFrame({
        'Title': [
            'Introduction to Climate-Smart Agriculture',
            'Water Harvesting Technologies',
            'Gender Mainstreaming in Agriculture',
            'Participatory Monitoring and Evaluation',
            'Scaling Up Successful Interventions'
        ],
        'Date': [
            '2024-03-15',
            '2024-05-20',
            '2024-07-10',
            '2024-08-25',
            '2024-10-12'
        ],
        'Duration': [
            '1h 15min',
            '1h 30min',
            '1h 00min',
            '1h 45min',
            '2h 00min'
        ],
        'Participants': [156, 203, 178, 142, 195]
    })
    
    st.dataframe(webinars, use_container_width=True, hide_index=True)
    
    # Presentation slides
    st.markdown("---")
    st.markdown("#### 📊 Presentation Slides")
    
    st.info("All presentation slides from workshops and training sessions are available in PDF and PowerPoint formats")
    
    st.button("📥 Download All Training Materials (ZIP)", use_container_width=True, type="primary")

with tab5:
    st.markdown("### Capitalization Plan")
    
    st.markdown("""
    The capitalization plan documents lessons learned, best practices, and 
    recommendations for scaling up successful interventions.
    """)
    
    # Executive summary
    with st.expander("📋 Executive Summary", expanded=True):
        st.markdown("""
        The ABCDryBASIN project has demonstrated significant impacts in building 
        drought resilience through integrated approaches combining:
        
        - **Smart Tools**: Satellite data + indigenous knowledge
        - **Living Labs**: On-farm demonstrations of climate-smart practices
        - **Stakeholder Participation**: Community-based governance
        - **Knowledge Sharing**: Multi-channel dissemination
        
        **Key Achievements:**
        - 25-35% yield increases from soil enrichment and intercropping
        - 40-80% reduction in soil erosion
        - 100-500 m³ water saved per hectare through harvesting
        - 2,340+ stakeholders actively engaged
        - 7 countries with strengthened drought resilience capacity
        """)
    
    # Key components
    st.markdown("#### 📑 Capitalization Components")
    
    components = {
        '1. Context Analysis': 'Baseline conditions, challenges, and opportunities in pilot areas',
        '2. Intervention Design': 'How Living Lab interventions were selected and designed',
        '3. Implementation Process': 'Step-by-step documentation of implementation',
        '4. Results & Impacts': 'Quantitative and qualitative outcomes',
        '5. Lessons Learned': 'What worked, what didn\'t, and why',
        '6. Success Factors': 'Critical elements for effective implementation',
        '7. Challenges & Solutions': 'Problems encountered and how they were addressed',
        '8. Scaling Pathways': 'Strategies for replication and scaling up',
        '9. Policy Recommendations': 'Advocacy points for enabling environment',
        '10. Sustainability Plan': 'How to sustain impacts beyond project'
    }
    
    for component, description in components.items():
        with st.expander(component):
            st.markdown(description)
            st.button(f"📄 View Full Section", key=f"cap_{component}")
    
    st.markdown("---")
    
    # Best practices
    st.markdown("#### ✨ Best Practices for Replication")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Technical Best Practices**")
        st.success("""
        ✅ Soil Enrichment
        - Start with farmer-accessible organic materials
        - Combine with water conservation
        - Monitor soil health indicators
        
        ✅ Intercropping
        - Match crop combinations to local conditions
        - Ensure compatible growth patterns
        - Test before large-scale adoption
        
        ✅ Water Harvesting
        - Conduct thorough site assessment
        - Right-size infrastructure
        - Community ownership essential
        """)
    
    with col2:
        st.markdown("**Social & Institutional Best Practices**")
        st.success("""
        ✅ Gender Inclusion
        - Set explicit gender targets
        - Provide capacity building
        - Address time and mobility constraints
        
        ✅ Stakeholder Engagement
        - Start with community priorities
        - Ensure transparent communication
        - Formal and informal channels
        
        ✅ Governance
        - Build on existing structures
        - Clarify roles and responsibilities
        - Link to policy processes
        """)
    
    # Scaling strategies
    st.markdown("---")
    st.markdown("#### 🚀 Scaling Strategies")
    
    st.markdown("""
    **Vertical Scaling (Institutionalization):**
    - Integration into government agricultural extension programs
    - Inclusion in national climate adaptation plans
    - Alignment with regional drought management strategies
    
    **Horizontal Scaling (Geographic Expansion):**
    - Farmer-to-farmer learning networks
    - Replication in similar agro-ecological zones
    - South-South knowledge exchange
    
    **Functional Scaling (Diversification):**
    - Adaptation of interventions to different contexts
    - Integration with other development programs
    - Innovation and continuous improvement
    """)
    
    # Download full plan
    st.markdown("---")
    st.markdown("### 📥 Download Complete Capitalization Plan")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.button("📄 Full Report (PDF)", use_container_width=True, type="primary")
    
    with col2:
        st.button("📊 Summary Slides (PPT)", use_container_width=True)
    
    with col3:
        st.button("📈 Infographics (ZIP)", use_container_width=True)

# Footer
st.markdown("---")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### 📧 Contact")
    st.markdown("""
    **Project Coordination**
    Email: info@abcdrybasin.org
    Phone: +XXX XXX XXXX
    """)

with col2:
    st.markdown("### 🔗 Connect")
    st.markdown("""
    [Website](#) | [Twitter](#) | [LinkedIn](#)
    [Facebook](#) | [YouTube](#)
    """)

with col3:
    st.markdown("### 📍 Visit")
    st.markdown("""
    **Project Office**
    [Address Line 1]
    [Address Line 2]
    [City, Country]
    """)

st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; padding: 1rem;">
    <small>
    All materials are licensed under Creative Commons (CC BY 4.0) unless otherwise stated.<br>
    © 2025 ABCDryBASIN Project | Last Updated: November 2024
    </small>
</div>
""", unsafe_allow_html=True)
