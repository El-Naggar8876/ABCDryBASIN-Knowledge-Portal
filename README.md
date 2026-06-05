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

4. Configure Google Earth Engine credentials (see **Sensitive files & configuration** below):
   - Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`
   - Fill in the values from your service-account JSON key
   - This real `secrets.toml` is git-ignored and must never be committed

## Sensitive files & configuration

Some files are **required to run the app but must never be published** — not in a private repo, and especially not when this repo is made public. They are listed in `.gitignore`, which means Git **never uploads them to GitHub at all**; they exist only on each user's local machine.

**Files that stay local (never committed):**

| File | What it is | How to get it |
|---|---|---|
| `.streamlit/secrets.toml` | Real Earth Engine service-account credentials | Copy from `secrets.toml.example` and fill in |
| `abcdrybasin-JSON key.json` (or similar) | The raw GEE service-account key | Downloaded from Google Cloud Console by an admin |

**Files that are safe and committed (so collaborators know the structure):**

- `.streamlit/secrets.toml.example` — a placeholder template with no real secrets.

### How a new collaborator sets up credentials

1. Ask a project admin (account `abcdrybasin.wdpp@gmail.com`) for the service-account key, sent through a secure channel (not email/Git).
2. Copy `.streamlit/secrets.toml.example` → `.streamlit/secrets.toml`.
3. Open the JSON key and copy each field into the matching key in `secrets.toml`.
4. Run the app — it should report a successful Earth Engine connection.

> Why not just hide the file inside the repo? Git has no "visible to my team but hidden from the public" setting for a committed file: a committed file is seen by **everyone** who can access the repo (which becomes the whole world when public). The only safe approach is to keep secrets **out of Git entirely** via `.gitignore` and share them privately — which is exactly what this project does. If a key is ever committed by accident, rotate it immediately in Google Cloud Console → IAM → Service Accounts → `ee-runner` → Keys.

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
