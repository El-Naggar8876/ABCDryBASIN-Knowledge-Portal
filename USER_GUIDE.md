# User Guide

## ABCDryBASIN Knowledge Portal - User Guide

Welcome to the ABCDryBASIN Knowledge Portal! This guide will help you navigate and use all features of the dashboard.

---

## Table of Contents

1. [Getting Started](#getting-started)
2. [Dashboard Overview](#dashboard-overview)
3. [Data Explorer](#data-explorer)
4. [Socioeconomic Analysis](#socioeconomic-analysis)
5. [Living Labs](#living-labs)
6. [Stakeholder Participation](#stakeholder-participation)
7. [Dissemination](#dissemination)
8. [Tips and Best Practices](#tips-and-best-practices)

---

## Getting Started

### Accessing the Dashboard

1. Open your web browser
2. Navigate to the dashboard URL (e.g., `http://localhost:8501` or your deployed URL)
3. Wait for the Google Earth Engine connection to initialize

### Selecting a Pilot Area

- Use the **sidebar** on the left to select your pilot area of interest
- Choose from: Egypt, Ethiopia, Jordan, Lebanon, Nigeria, Tunisia, or Yemen
- The selection applies across all pages

---

## Dashboard Overview

### Home Page

The home page provides:
- Quick statistics on pilot areas, data layers, and Living Lab sites
- Project overview and objectives
- Quick links to different sections
- Getting started tips

### Navigation

- Use the **page menu** (top of sidebar or hamburger menu) to navigate between sections
- Each section is designed as a separate page for better organization

---

## Data Explorer

### Purpose
Visualize geospatial data, drought indices, and temporal trends using Google Earth Engine.

### Features

#### Interactive Map
1. **Base Layers**: Choose between OpenStreetMap and Satellite imagery
2. **Data Layers**: Toggle on/off different layers:
   - Precipitation (CHIRPS)
   - NDVI (vegetation index)
   - Land Cover
   - Elevation
   - Demo Sites

3. **Layer Control**: Use the layer control in the top-right of the map

#### Date Range Selection
- Use the date picker in the sidebar to select analysis period
- Start date: Earliest available data (2000-01-01)
- End date: Current date

#### Time Series Analysis
1. Select dataset (Precipitation, NDVI, Temperature)
2. Choose aggregation method (Monthly, Seasonal, Annual)
3. Click "Generate Time Series"
4. Download data as CSV

#### Statistics
- Calculate drought statistics for the selected area and period
- View mean precipitation, NDVI, and analysis duration
- Use for drought assessment and monitoring

### Tips
- Shorter time periods load faster
- Use NDVI to monitor vegetation health
- Precipitation data helps assess water availability
- Combine multiple layers for comprehensive analysis

---

## Socioeconomic Analysis

### Purpose
Explore survey data, vulnerability indices, and socioeconomic indicators.

### Sections

#### Survey Data
- View key indicators: poverty rate, water access, gender equality
- Explore water demand by sector
- Analyze disease prevalence
- Check pollution and health indices

#### Vulnerability Indices
- **SVI**: Social Vulnerability Index
- **MSRRI**: Multi-dimensional Social Resilience and Risk Index
- **Drought Risk**: Composite drought risk assessment
- **Climate Vulnerability**: Climate change vulnerability score

**Interpretation**: Higher values indicate greater vulnerability/risk

#### Demographics
- Population distribution by age group
- Gender distribution in agriculture
- Education levels
- Livelihood sources

#### Comparative Analysis
- Compare indicators across all pilot areas
- Identify patterns and outliers
- Download comparison data

### Tips
- Use the heatmap to quickly compare vulnerability across areas
- Gauge charts provide quick visual assessment
- Export data for further analysis in Excel/R/Python

---

## Living Labs

### Purpose
Explore climate-smart interventions and their results from demonstration sites.

### Sections

#### Demo Sites Map
- View locations of all Living Lab sites
- Sites are color-coded by intervention type:
  - 🌱 Green: Soil Enrichment
  - 💧 Blue: Water Harvesting
  - 🌾 Orange: Intercropping
  - 🛡️ Red: Erosion Control

#### Results Overview
- Average yield increases
- Water savings
- Soil loss reduction
- Number of active sites

#### Intervention Details
Select specific interventions to view:
- Objectives and methods
- Benefits and impacts
- Implementation timeline
- Successful practices

**Interventions Available:**
1. **Soil Enrichment**: Improve fertility and water retention
2. **Intercropping**: Maximize land use and biodiversity
3. **Water Harvesting**: Capture and store rainwater
4. **Erosion Control**: Prevent soil degradation

#### Impact Analysis
- Economic impact (income increase, ROI)
- Environmental benefits
- Social impact indicators
- Lessons learned

### Tips
- Click on demo site markers for detailed information
- Compare results across different interventions
- Read lessons learned before replication
- Use ROI data for investment decisions

---

## Stakeholder Participation

### Purpose
Explore stakeholder engagement, LWGG activities, and participatory approaches.

### Sections

#### LWGG Activities
- **Local Water Governance Groups** facilitate community-based water management
- View membership statistics, meeting frequency
- Explore activity distribution and impact
- Read success stories

#### SWOT Analysis
Strategic analysis framework:
- **Strengths**: Internal positive factors
- **Weaknesses**: Internal constraints
- **Opportunities**: External favorable conditions
- **Threats**: External challenges

Use strategic recommendations to develop action plans.

#### Participation Metrics
- Total participants and satisfaction rates
- Stakeholder groups breakdown
- Engagement methods
- Participation trends over time
- Common feedback themes

#### Stakeholder Mapping
- **Power-Interest Matrix**: Identifies key stakeholders
  - **Key Players**: High power, high interest → Collaborate closely
  - **Keep Satisfied**: High power, low interest → Regular updates
  - **Keep Informed**: Low power, high interest → Consultation
  - **Monitor**: Low power, low interest → General information

### Tips
- Use SWOT analysis for strategic planning
- Identify key players for partnership
- Learn from success stories
- Track participation trends to improve engagement

---

## Dissemination

### Purpose
Access project outputs, reports, videos, blogs, and resources.

### Sections

#### Reports & Publications
- Annual reports
- Technical reports
- Policy briefs
- Research papers
- Evaluation reports
- Best practices compendiums

**Actions**: Download PDF, view online, or preview

#### Videos & Multimedia
- Living Lab success stories
- Demonstration videos
- Stakeholder interviews
- Training materials
- Event documentation

**Categories**: All Videos, Living Labs, Interviews, Training, Events

#### Blogs & Articles
- Project insights and experiences
- Innovation stories
- Gender and youth perspectives
- Governance analysis
- Economic assessments

**Features**: Read full articles, share on social media, subscribe to newsletter

#### Training Materials
- **Farmer Training Guides**: Practical manuals for farmers
- **Extension Resources**: Tools for extension agents
- **Webinar Recordings**: Online training sessions
- **Presentation Slides**: Workshop materials

#### Capitalization Plan
Comprehensive documentation of:
- Context and baseline
- Intervention design
- Implementation process
- Results and impacts
- Lessons learned
- Scaling strategies
- Policy recommendations

### Tips
- Filter resources by type and date
- Download training materials for offline use
- Subscribe to newsletter for updates
- Share valuable resources with colleagues
- Use capitalization plan for replication

---

## Tips and Best Practices

### General Navigation
- Use browser's back button to return to previous page
- Refresh the page if data doesn't load
- Clear cache if experiencing issues

### Data Download
- CSV format for data analysis
- PDF for reports and documentation
- Images can be right-clicked and saved

### Performance
- First load may be slow (GEE initialization)
- Subsequent loads are faster (caching)
- Limit date ranges for faster loading
- Close unused tabs to free memory

### Mobile Use
- Dashboard is responsive and works on tablets/phones
- Some features work better on desktop (maps, charts)
- Landscape orientation recommended for tablets

### Data Interpretation
- Always check dates and units
- Read metadata and descriptions
- Compare across time periods and areas
- Validate findings with local knowledge

### Troubleshooting

**Map not loading:**
- Check internet connection
- Refresh the page
- Try a different browser

**GEE connection failed:**
- Contact administrator
- Check credentials configuration

**Slow performance:**
- Reduce date range
- Close other browser tabs
- Clear browser cache

### Getting Help
- Hover over ℹ️ icons for tooltips
- Expand "📖 How to Interpret" sections
- Read methodology notes
- Contact support: info@abcdrybasin.org

---

## Keyboard Shortcuts

- `Ctrl + R` or `Cmd + R`: Refresh page
- `Ctrl + F` or `Cmd + F`: Search on page
- `Ctrl + P` or `Cmd + P`: Print/Save as PDF

---

## Best Practices for Analysis

1. **Start broad, then narrow**: Begin with overview, then drill down
2. **Compare across dimensions**: Time, space, interventions
3. **Validate with ground truth**: Cross-check with local knowledge
4. **Document insights**: Take notes, export data
5. **Share findings**: Use download and share features
6. **Provide feedback**: Help improve the dashboard

---

## Updates and Maintenance

- Dashboard is regularly updated with new data
- New features added based on user feedback
- Check "Last Updated" date on each page
- Subscribe to newsletter for major updates

---

## Contact and Support

**Technical Support**: tech@abcdrybasin.org
**Project Information**: info@abcdrybasin.org
**Feedback**: feedback@abcdrybasin.org

**Office Hours**: Monday-Friday, 9:00 AM - 5:00 PM (local time)

---

## Appendix

### Glossary
- **CHIRPS**: Climate Hazards Group InfraRed Precipitation with Station data
- **NDVI**: Normalized Difference Vegetation Index
- **VCI**: Vegetation Condition Index
- **SVI**: Social Vulnerability Index
- **MSRRI**: Multi-dimensional Social Resilience and Risk Index
- **LWGG**: Local Water Governance Groups
- **RCP**: Representative Concentration Pathway
- **GEE**: Google Earth Engine

### Data Sources
- Satellite data: Google Earth Engine
- Survey data: Field surveys and household interviews
- Vulnerability indices: Standardized calculation methodologies
- Living Lab data: Monitoring and evaluation systems

---

*Last Updated: November 2024*
*Version: 1.0*
