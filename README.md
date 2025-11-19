# ABCDryBASIN Knowledge Portal

An interactive dashboard for drought resilience decision-support, integrating Google Earth Engine geospatial data, socioeconomic indicators, and Living Lab results from pilot areas across Egypt, Ethiopia, Jordan, Lebanon, Nigeria, Tunisia, and Yemen.

## Features

- **Interactive Geospatial Mapping**: Access hydro-climatic data (CHIRPS, TRMM, ERA5), drought indices (NDVI, VCI, CMI, SPI, SPEI), and thematic maps
- **Time-Series Analysis**: Visualize temporal trends in rainfall, drought indices, and socioeconomic indicators
- **Scenario Comparison**: Compare climate scenarios (RCP 4.5 vs RCP 8.5)
- **Living Labs Integration**: Display results from soil enrichment, intercropping, water harvesting, and erosion control interventions
- **Stakeholder Participation**: LWGG activities and SWOT analysis
- **Dissemination Hub**: Access to blogs, videos, reports, and capitalization plans

## Installation

1. Clone the repository:
```bash
git clone https://github.com/your-org/ABCDryBASIN-Knowledge-Portal.git
cd ABCDryBASIN-Knowledge-Portal
```

2. Create a virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure Google Earth Engine credentials:
   - The credentials are stored in `.streamlit/secrets.toml`
   - Ensure the file is not committed to version control

## Usage

Run the Streamlit dashboard:
```bash
streamlit run app.py
```

The dashboard will open in your browser at `http://localhost:8501`

## Project Structure

```
ABCDryBASIN-Knowledge-Portal/
├── app.py                      # Main Streamlit application
├── config/
│   ├── pilot_areas.py          # Pilot area coordinates and metadata
│   └── datasets.py             # GEE dataset configurations
├── modules/
│   ├── gee_auth.py             # Google Earth Engine authentication
│   ├── gee_data.py             # GEE data fetching functions
│   ├── visualizations.py       # Plotting and chart functions
│   └── utils.py                # Helper functions
├── pages/
│   ├── 1_Data_Explorer.py      # Interactive map and data layers
│   ├── 2_Socioeconomic.py      # Survey data and vulnerability indices
│   ├── 3_Living_Labs.py        # Living Lab results
│   ├── 4_Stakeholder.py        # Stakeholder participation
│   └── 5_Dissemination.py      # Outputs and resources
├── assets/
│   └── styles.css              # Custom CSS styling
├── data/
│   └── sample_data/            # Sample datasets
├── requirements.txt
└── README.md
```

## Pilot Areas

- Egypt
- Ethiopia
- Jordan
- Lebanon
- Nigeria
- Tunisia
- Yemen

## Contributing

This is a project-specific dashboard for the ABCDryBASIN initiative. For contributions or questions, please contact the project team.

## License

[Specify License]

## Acknowledgments

ABCDryBASIN project partners and stakeholders.
