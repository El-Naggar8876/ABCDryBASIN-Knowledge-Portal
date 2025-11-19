# Quick Start Guide

## 🚀 Get Started in 3 Steps

### 1️⃣ Install Dependencies

```powershell
# Navigate to the project directory
cd C:\Users\ael015\Documents\GitHub\ABCDryBASIN-Knowledge-Portal

# Create virtual environment (recommended)
python -m venv venv
venv\Scripts\activate

# Install required packages
pip install -r requirements.txt
```

### 2️⃣ Verify Configuration

Your Google Earth Engine credentials are already configured in `.streamlit\secrets.toml`.

✅ Configuration is ready!

### 3️⃣ Launch the Dashboard

```powershell
streamlit run app.py
```

The dashboard will automatically open in your browser at `http://localhost:8501`

---

## 📁 Project Structure

```
ABCDryBASIN-Knowledge-Portal/
│
├── app.py                          # Main application entry point
│
├── config/                         # Configuration files
│   ├── pilot_areas.py             # Pilot area coordinates and metadata
│   └── datasets.py                # GEE dataset configurations
│
├── modules/                        # Core functionality modules
│   ├── gee_auth.py                # Google Earth Engine authentication
│   ├── gee_data.py                # GEE data fetching functions
│   ├── visualizations.py          # Chart and plot creation
│   └── utils.py                   # Helper utilities
│
├── pages/                          # Streamlit multi-page app
│   ├── 1_📊_Data_Explorer.py      # Interactive map and GEE data
│   ├── 2_💰_Socioeconomic_Analysis.py  # Survey and vulnerability data
│   ├── 3_🌱_Living_Labs.py        # Living Lab interventions
│   ├── 4_👥_Stakeholder_Participation.py  # LWGG and SWOT
│   └── 5_📢_Dissemination.py      # Reports, videos, resources
│
├── assets/                         # Static assets
│   └── styles.py                  # Custom CSS styles
│
├── .streamlit/                     # Streamlit configuration
│   ├── config.toml                # App configuration
│   └── secrets.toml               # GEE credentials (DO NOT COMMIT!)
│
├── data/                           # Data directory (if needed)
│   └── sample_data/               # Sample datasets
│
├── requirements.txt                # Python dependencies
├── .gitignore                     # Git ignore rules
├── README.md                      # Project overview
├── INSTALL.md                     # Installation instructions
├── USER_GUIDE.md                  # Detailed user guide
└── QUICKSTART.md                  # This file
```

---

## 🎯 What You Can Do

### 📊 Data Explorer
- View interactive maps with satellite data
- Toggle precipitation, NDVI, land cover layers
- Generate time series charts
- Calculate drought statistics

### 💰 Socioeconomic Analysis
- Explore survey data and indicators
- View vulnerability indices (SVI, MSRRI)
- Analyze demographics
- Compare across pilot areas

### 🌱 Living Labs
- View demo site locations
- Explore intervention results
- Analyze economic and environmental impacts
- Read success stories

### 👥 Stakeholder Participation
- Track LWGG activities
- Perform SWOT analysis
- View participation metrics
- Analyze stakeholder mapping

### 📢 Dissemination
- Access reports and publications
- Watch videos
- Read blogs
- Download training materials
- View capitalization plan

---

## 🔧 Common Commands

```powershell
# Activate virtual environment
venv\Scripts\activate

# Run the dashboard
streamlit run app.py

# Run on a different port
streamlit run app.py --server.port 8502

# Deactivate virtual environment
deactivate

# Update dependencies
pip install --upgrade -r requirements.txt
```

---

## 🆘 Troubleshooting

### Dashboard won't start
```powershell
# Check Python version (should be 3.8+)
python --version

# Reinstall dependencies
pip install --force-reinstall -r requirements.txt
```

### GEE Authentication Error
- Check that `.streamlit\secrets.toml` exists
- Verify credentials are correctly formatted
- Ensure no extra spaces in the credentials

### Port Already in Use
```powershell
# Use a different port
streamlit run app.py --server.port 8502
```

---

## 📚 Documentation

- **README.md**: Project overview and features
- **INSTALL.md**: Detailed installation guide
- **USER_GUIDE.md**: Complete user manual
- **This file**: Quick start reference

---

## 🌍 Pilot Areas

The dashboard supports 7 pilot areas:
- 🇪🇬 Egypt
- 🇪🇹 Ethiopia
- 🇯🇴 Jordan
- 🇱🇧 Lebanon
- 🇳🇬 Nigeria
- 🇹🇳 Tunisia
- 🇾🇪 Yemen

---

## 💡 Tips

1. **First-time loading** may take 30-60 seconds for GEE authentication
2. **Use the sidebar** to select pilot areas
3. **Date ranges** affect loading speed - use shorter periods for faster results
4. **Download data** as CSV for further analysis
5. **Mobile friendly** but best viewed on desktop/tablet

---

## 📞 Support

- **Email**: info@abcdrybasin.org
- **Technical Issues**: Check INSTALL.md and USER_GUIDE.md
- **Feedback**: We welcome your suggestions!

---

## 🎉 You're Ready!

Run `streamlit run app.py` and start exploring!

Happy analyzing! 🚀
