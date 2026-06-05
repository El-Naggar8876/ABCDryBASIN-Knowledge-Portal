"""
Google Earth Engine dataset configurations
Contains dataset IDs, band names, and visualization parameters
"""

# Hydro-climatic datasets
HYDROCLIMATIC_DATASETS = {
    "CHIRPS": {
        "id": "UCSB-CHG/CHIRPS/DAILY",
        "name": "CHIRPS Daily Precipitation",
        "band": "precipitation",
        "scale": 5566,
        "units": "mm/day",
        "vis_params": {
            "min": 0,
            "max": 50,
            "palette": ["white", "blue", "darkblue", "purple"]
        },
        "description": "Climate Hazards Group InfraRed Precipitation with Station data"
    },
    "TRMM": {
        "id": "TRMM/3B42",
        "name": "TRMM 3B42 Precipitation",
        "band": "precipitation",
        "scale": 27830,
        "units": "mm/hour",
        "vis_params": {
            "min": 0,
            "max": 5,
            "palette": ["white", "cyan", "blue", "darkblue"]
        },
        "description": "Tropical Rainfall Measuring Mission 3-hourly precipitation"
    },
    "ERA5": {
        "id": "ECMWF/ERA5/DAILY",
        "name": "ERA5 Daily Temperature",
        "band": "mean_2m_air_temperature",
        "scale": 27830,
        "units": "K",
        "vis_params": {
            "min": 250,
            "max": 320,
            "palette": ["blue", "cyan", "yellow", "orange", "red"]
        },
        "description": "ERA5 climate reanalysis data"
    }
}

# Drought indices
DROUGHT_INDICES = {
    "NDVI": {
        "id": "MODIS/006/MOD13A2",
        "name": "NDVI (Vegetation Index)",
        "band": "NDVI",
        "scale": 1000,
        "units": "index",
        "vis_params": {
            "min": -2000,
            "max": 10000,
            "palette": ["brown", "yellow", "green", "darkgreen"]
        },
        "description": "Normalized Difference Vegetation Index from MODIS"
    },
    "EVI": {
        "id": "MODIS/006/MOD13A2",
        "name": "EVI (Enhanced Vegetation Index)",
        "band": "EVI",
        "scale": 1000,
        "units": "index",
        "vis_params": {
            "min": -2000,
            "max": 10000,
            "palette": ["brown", "yellow", "lightgreen", "darkgreen"]
        },
        "description": "Enhanced Vegetation Index from MODIS"
    },
    "VCI": {
        "id": "MODIS/006/MOD13A2",
        "name": "VCI (Vegetation Condition Index)",
        "band": "NDVI",  # VCI will be calculated from NDVI
        "scale": 1000,
        "units": "index",
        "vis_params": {
            "min": 0,
            "max": 100,
            "palette": ["red", "orange", "yellow", "lightgreen", "green"]
        },
        "description": "Vegetation Condition Index (derived from NDVI)"
    }
}

# Thematic maps
THEMATIC_MAPS = {
    "LANDCOVER": {
        "id": "MODIS/006/MCD12Q1",
        "name": "Land Cover",
        "band": "LC_Type1",
        "scale": 500,
        "units": "class",
        "vis_params": {
            "min": 1,
            "max": 17,
            "palette": [
                "05450a", "086a10", "54a708", "78d203", "009900",
                "c6b044", "dcd159", "dade48", "fbff13", "b6ff05",
                "27ff87", "c24f44", "a5a5a5", "ff6d4c", "69fff8",
                "f9ffa4", "1c0dff"
            ]
        },
        "description": "MODIS Land Cover Type"
    },
    "SOIL": {
        "id": "OpenLandMap/SOL/SOL_TEXTURE-CLASS_USDA-TT_M/v02",
        "name": "Soil Texture",
        "band": "b0",
        "scale": 250,
        "units": "class",
        "vis_params": {
            "min": 1,
            "max": 12,
            "palette": ["d5c36b", "b96947", "9d3706", "ae868f", "f86714", "46d143",
                       "368f20", "3e5a14", "ffd557", "fff72e", "ff5a9d", "ff005b"]
        },
        "description": "Soil texture classification (USDA)"
    },
    "ELEVATION": {
        "id": "USGS/SRTMGL1_003",
        "name": "Elevation (SRTM)",
        "band": "elevation",
        "scale": 30,
        "units": "meters",
        "vis_params": {
            "min": 0,
            "max": 3000,
            "palette": ["green", "yellow", "brown", "white"]
        },
        "description": "Shuttle Radar Topography Mission elevation"
    },
    "POPULATION": {
        "id": "CIESIN/GPWv411/GPW_Population_Density",
        "name": "Population Density",
        "band": "population_density",
        "scale": 927.67,
        "units": "people/km²",
        "vis_params": {
            "min": 0,
            "max": 1000,
            "palette": ["white", "yellow", "orange", "red", "darkred"]
        },
        "description": "Gridded Population of the World density"
    }
}

# Climate scenario datasets
CLIMATE_SCENARIOS = {
    "RCP45": {
        "name": "RCP 4.5 (Moderate Emissions)",
        "description": "Representative Concentration Pathway 4.5 - stabilization scenario"
    },
    "RCP85": {
        "name": "RCP 8.5 (High Emissions)",
        "description": "Representative Concentration Pathway 8.5 - high emissions scenario"
    }
}

# ---------------------------------------------------------------------------
# WaPOR status (FAO Water Productivity Open-access Portal)
# ---------------------------------------------------------------------------
# WaPOR AETI (Actual EvapoTranspiration + Interception) is NOT in the public
# GEE catalog. It is FAO's own hosted product, separate from GEE.
#
# GEE alternatives included in CLIMATE_SERVICES below:
#   • ET_MODIS  – MOD16A2GF, 500 m, 8-day, Penman-Monteith-based, 2000-2025
#   • ET_ERA5   – ERA5-Land total_evaporation_sum, ~11 km, daily, 1950-present
#
# To add WaPOR later:
#   1. Download L2 (250 m, dekadal) GeoTIFFs from https://wapor.apps.fao.org/
#      or via the Python package:  pip install wapordl
#   2. Upload to your GEE Assets:
#        earthengine upload imageCollection \
#          --asset_id projects/abcdrybasin/assets/WaPOR_L2_AETI_Tunisia ...
#   3. Update ET_MODIS below:  "id": "projects/abcdrybasin/assets/WaPOR_L2_AETI_Tunisia"
#      The band/scale/vis_params structure is already WaPOR-compatible (mm/day).
# ---------------------------------------------------------------------------
WAPOR_STATUS = {
    "in_gee_catalog": True,   # WaPOR v3 Level 1 is now in the public GEE catalog
    "alternative_in_config": "ET_MODIS",
    "portal": "https://wapor.apps.fao.org/",
    "python_package": "wapordl",
    "gee_asset_path_template": "projects/abcdrybasin/assets/WaPOR_L2_AETI_{country}",
}


# ---------------------------------------------------------------------------
# WaPOR (FAO Water Productivity) layers — v3.
#
# Level 1 (~250 m, dekadal, continental Africa & Near East) IS in the public
# GEE catalog (FAO/WAPOR/3/L1_*_D) and works out of the box.
#
# Level 2 (~100 m) is NOT a public GEE dataset. To use it, download the WaPOR L2
# GeoTIFFs from the portal (https://wapor.apps.fao.org/) and upload them to your
# own GEE project as an ImageCollection, then put that asset ID in `l2_id`
# below. While `l2_id` is empty, the Level-2 option falls back gracefully and
# the page shows a short "not configured" note.
#
# Per band: scale_factor multiplies raw values to physical units; vis_params
# are expressed in those physical units.
# ---------------------------------------------------------------------------
WAPOR_LAYERS = {
    "AETI": {
        "name": "Actual Evapotranspiration & Interception (WaPOR)",
        "l1_id":   "FAO/WAPOR/3/L1_AETI_D",
        "l1_band": "L1-AETI-D",
        "l2_id":   "",            # ← set to your uploaded L2 ImageCollection asset
        "l2_band": "L2-AETI-D",
        "scale_factor": 0.1,      # raw × 0.1 = mm/day
        "units": "mm/day",
        "default_days": 120,      # average the most recent ~12 dekads
        "vis_params": {
            "min": 0, "max": 8,
            "palette": ["ffffff", "d9f0f7", "a6d8ef", "6cb0d6",
                        "3b82bd", "1f5fa6", "08306b"],
        },
    },
    "NPP": {
        # NPP is published only in WaPOR v2 (dekadal, ~250 m), band uses
        # underscores. Data ends 2023-03-01, so cs_tile_wapor falls back to the
        # latest available dekad automatically.
        "name": "Net Primary Productivity (WaPOR)",
        "l1_id":   "FAO/WAPOR/2/L1_NPP_D",
        "l1_band": "L1_NPP_D",
        "l2_id":   "",
        "l2_band": "L2_NPP_D",
        "scale_factor": 0.001,    # raw × 0.001 = g/m²/day  (max raw 5000 → 5)
        "units": "g/m²/day",
        "default_days": 120,
        "vis_params": {
            "min": 0, "max": 6,
            "palette": ["fffde7", "d9f0a3", "addd8e", "41ab5d",
                        "238b45", "005a32"],
        },
    },
    "RET": {
        "name": "Reference Evapotranspiration (WaPOR)",
        "l1_id":   "FAO/WAPOR/3/L1_RET_D",
        "l1_band": "L1-RET-D",
        "l2_id":   "",            # RET is an L1 product; L2 usually not produced
        "l2_band": "L2-RET-D",
        "scale_factor": 0.1,      # raw × 0.1 = mm/day
        "units": "mm/day",
        "default_days": 120,
        "vis_params": {
            "min": 0, "max": 12,
            "palette": ["ffffff", "fff7bc", "fee391", "fec44f",
                        "fe9929", "ec7014", "cc4c02"],
        },
    },
}


# ---------------------------------------------------------------------------
# Climate Services layers (beta)
# Each entry is self-contained for GEE map rendering.
#
# Fields:
#   id              – GEE ImageCollection asset ID
#   name            – Display name (plain language)
#   band            – Band to select
#   scale           – Native pixel size in metres (for reduceRegion / export)
#   scale_factor    – Multiply raw value to get physical units
#   units           – Physical units after applying scale_factor
#   cadence         – Temporal repeat
#   availability    – Date range in GEE
#   vis_params      – Raw-value vis params for ee.Image.visualize()
#   why_useful      – Plain-language explanation for partners
#   citation        – Data citation string
#   source_url      – Canonical DOI / catalog URL
#   default_days    – Default date-window length (keeps GEE quota low)
#   derived         – True when the layer is computed from a base dataset
#   derivation_note – How derivation works (only for derived=True)
# ---------------------------------------------------------------------------
CLIMATE_SERVICES = {

    # ------------------------------------------------------------------
    # 1. Land Surface Temperature – MODIS MOD11A2
    # ------------------------------------------------------------------
    "LST": {
        "id": "MODIS/061/MOD11A2",
        "name": "Land Surface Temperature (MODIS)",
        "band": "LST_Day_1km",
        "scale": 1000,
        "scale_factor": 0.02,          # raw × 0.02 = Kelvin; −273.15 = °C
        "units": "°C  (raw × 0.02 − 273.15)",
        "cadence": "8-day composite",
        "availability": "2000-02-18 – present (~5 days lag)",
        "vis_params": {
            "min": 14000,              # ~7 °C
            "max": 16000,              # ~47 °C
            "palette": [
                "040274", "040281", "0502a3", "0502b8", "0502ce",
                "0602ff", "235cb1", "307ef3", "269db1", "30c8e2",
                "3be285", "3ae237", "b5e22e", "d6e21f", "fff705",
                "ffd611", "ffb613", "ff8b13", "ff6e08", "ff500d",
                "ff0000", "de0101", "c21301", "911003"
            ],
        },
        "why_useful": (
            "Shows how hot the ground surface is — not air temperature. "
            "High LST reveals bare-soil heat stress, urban heat islands, "
            "and where Ichkeul's wetland is still providing evaporative cooling. "
            "Useful for irrigation scheduling and drought early warning."
        ),
        "citation": (
            "Wan Z., Hook S., Hulley G. (2021). MODIS/Terra Land Surface "
            "Temperature/Emissivity 8-Day L3 Global 1km SIN Grid V061. "
            "NASA EOSDIS Land Processes DAAC."
        ),
        "source_url": "https://doi.org/10.5067/MODIS/MOD11A2.061",
        "default_days": 32,
        "derived": False,
    },

    # ------------------------------------------------------------------
    # 2. Actual Evapotranspiration – MODIS MOD16A2GF
    #    (WaPOR AETI substitute; see WAPOR_STATUS above for swap path)
    # ------------------------------------------------------------------
    "ET_MODIS": {
        "id": "MODIS/061/MOD16A2GF",
        "name": "Evapotranspiration – MODIS MOD16A2GF",
        "band": "ET",
        "scale": 500,
        "scale_factor": 0.1,           # raw × 0.1 = mm per 8-day period
        "units": "mm / 8-day  (raw × 0.1)",
        "cadence": "8-day gap-filled",
        "availability": "2000-01-01 – 2025-12-27 (~1-year lag)",
        "vis_params": {
            "min": 0,
            "max": 300,
            "palette": [
                "ffffff", "fcd163", "99b718", "66a000",
                "3e8601", "207401", "056201", "004c00", "011301"
            ],
        },
        "why_useful": (
            "Actual ET is how much water the ecosystem is really consuming. "
            "High ET over Ichkeul's reed beds confirms healthy wetland function; "
            "declining ET signals drought stress or encroachment. "
            "This is the closest freely available GEE substitute for FAO WaPOR AETI "
            "(250 m dekadal); swap to a WaPOR asset when you have one."
        ),
        "citation": (
            "Running S.W., Mu Q., Zhao M. (2021). MOD16A2GF MODIS/Terra Net "
            "Evapotranspiration Gap-Filled 8-Day L4 Global 500m SIN Grid V061. "
            "NASA EOSDIS Land Processes DAAC."
        ),
        "source_url": "https://doi.org/10.5067/MODIS/MOD16A2GF.061",
        "default_days": 32,
        "derived": False,
        "wapor_substitute": True,
    },

    # ------------------------------------------------------------------
    # 3. Net Primary Productivity – MODIS MOD17A3HGF  (proxy for biomass)
    # ------------------------------------------------------------------
    "NPP": {
        "id": "MODIS/061/MOD17A3HGF",
        "name": "Net Primary Productivity – MODIS",
        "band": "Npp",
        "scale": 500,
        "scale_factor": 0.0001,        # raw × 0.0001 = kgC/m²/year
        "units": "kgC/m²/year  (raw × 0.0001)",
        "cadence": "annual (calendar year)",
        "availability": "2001-01-01 – 2025-01-01 (~1-year lag)",
        "vis_params": {
            "min": 0,
            "max": 19000,
            "palette": ["fffde7", "f9a825", "558b2f", "2e7d32", "1b5e20"],
        },
        "why_useful": (
            "NPP measures net carbon fixed by vegetation — a direct proxy for "
            "biomass and ecosystem productivity. Year-on-year declines in the "
            "Ichkeul catchment signal overgrazing, drought, or wetland degradation. "
            "Use this to track whether the living-lab interventions are restoring "
            "vegetation cover over time."
        ),
        "citation": (
            "Running S., Zhao M. (2021). MODIS/Terra Net Primary Production "
            "Gap-Filled Yearly L4 Global 500m SIN Grid V061. "
            "NASA EOSDIS Land Processes DAAC."
        ),
        "source_url": "https://doi.org/10.5067/MODIS/MOD17A3HGF.061",
        "default_days": 366,           # pull the full year
        "derived": False,
    },

    # ------------------------------------------------------------------
    # 4. Rainfall Anomaly (SPI proxy) – derived from CHIRPS Daily
    # ------------------------------------------------------------------
    "CHIRPS_ANOMALY": {
        "id": "UCSB-CHG/CHIRPS/DAILY",
        "name": "Rainfall Anomaly / SPI Proxy – CHIRPS",
        "band": "precipitation",
        "scale": 5566,
        "scale_factor": 1,             # mm/day; anomaly = current − baseline mean
        "units": "mm/day anomaly  (current month − 1981-2010 monthly mean)",
        "cadence": "monthly aggregate (computed from daily)",
        "availability": "1981-01-01 – ~2 months from real-time",
        "vis_params": {
            "min": -5,
            "max":  5,
            "palette": [
                "8b1a1a", "d73027", "fc8d59", "fee090", "ffffff",
                "e0f3f8", "91bfdb", "4575b4", "313695"
            ],
        },
        "why_useful": (
            "Shows whether a month has been wetter or drier than the 1981–2010 "
            "average. Red = drought anomaly; blue = above-normal rainfall. "
            "Essential for explaining why the Ichkeul wetland fills or dries out "
            "in a given season, and for triggering partner advisories."
        ),
        "citation": (
            "Funk C. et al. (2015). The climate hazards infrared precipitation "
            "with stations — a new environmental record for monitoring extremes. "
            "Sci. Data, 2, 150066. https://doi.org/10.1038/sdata.2015.66"
        ),
        "source_url": "https://developers.google.com/earth-engine/datasets/catalog/UCSB-CHG_CHIRPS_DAILY",
        "default_days": 60,
        "derived": True,
        "derivation_note": (
            "Anomaly = mean(current 30-day window) − mean(same calendar month, "
            "1981-2010 baseline). Computed at runtime from CHIRPS Daily. "
            "Requires ~15-25 s GEE compute per render; baseline mean is cached."
        ),
    },

    # ------------------------------------------------------------------
    # 5. Soil Moisture – SMAP L3 (SPL3SMP_E v006 + v005 for history)
    # ------------------------------------------------------------------
    "SOIL_MOISTURE": {
        "id": "NASA/SMAP/SPL3SMP_E/006",
        "id_historical": "NASA/SMAP/SPL3SMP_E/005",  # 2015-03-31 – 2023-12-03
        "name": "Soil Moisture – SMAP L3",
        "band": "soil_moisture_am",    # ascending (6 am local) pass
        "scale": 9000,                 # ~9 km EASE-Grid
        "scale_factor": 1,
        "units": "m³/m³  (volume fraction, ~top 5 cm)",
        "cadence": "daily (2-3 day revisit)",
        "availability": "2015-03-31 – present  (v005 + v006 combined)",
        "vis_params": {
            "min": 0.0,
            "max": 0.5,
            "palette": ["0300ff", "418504", "efff07", "ff0303"],
        },
        "why_useful": (
            "Surface soil moisture (top ~5 cm) shows how much water is in the "
            "soil before a rain event or irrigation cycle. Low values flag drought "
            "stress on crops and pastures; high values indicate waterlogging risk. "
            "For Ichkeul, tracking the seasonal drying of the lakebed margins is "
            "critical for grazing and invasive species management decisions."
        ),
        "citation": (
            "O'Neill P.E. et al. (2021). SMAP L3 Radiometer Global Daily 9 km "
            "EASE-Grid Soil Moisture, Version 6. NASA National Snow and Ice "
            "Data Center DAAC. https://doi.org/10.5067/HH4SZ2PXSP6Q"
        ),
        "source_url": "https://doi.org/10.5067/HH4SZ2PXSP6Q",
        "default_days": 30,
        "derived": False,
        "usage_note": (
            "v006 starts 2023-12-04. For dates before that, query "
            "'id_historical' (v005). The portal layer merges both at runtime."
        ),
    },
}


# ---------------------------------------------------------------------------
# Areas of Interest for Climate Services
# Swap approximate bbox for a real GeoJSON boundary by replacing
# bbox_geojson with an ee.Geometry.Polygon from your uploaded asset, e.g.:
#   ee.FeatureCollection('projects/abcdrybasin/assets/Ichkeul_boundary').geometry()
# ---------------------------------------------------------------------------
AREAS_OF_INTEREST = {
    "Ichkeul_Tunisia": {
        "display_name": "Ichkeul Basin, Tunisia",
        "pilot_area": "Tunisia",
        "center": [37.17, 9.67],       # [lat, lon]
        "zoom": 11,
        # Approximate bounding box  ──  replace with real boundary when available.
        # NW corner: 37.35°N 9.40°E   SE corner: 37.02°N 9.90°E
        "bbox": {
            "west":  9.40,
            "south": 37.02,
            "east":  9.90,
            "north": 37.35,
        },
        # GEE-ready rectangle; overwrite with ee.Geometry from your asset later:
        # geometry = ee.Geometry.Rectangle([west, south, east, north])
        "boundary_status": "approximate_bbox",
        "boundary_note": (
            "Approximate bbox covering Lake Ichkeul and the surrounding Ichkeul "
            "National Park (Ramsar site). Replace 'bbox' and set "
            "boundary_status='real_boundary' once you provide a GeoJSON / GEE asset."
        ),
        "gee_asset_path": None,        # e.g. 'projects/abcdrybasin/assets/Ichkeul_boundary'
    },
}


def get_dataset_config(dataset_category, dataset_name):
    """Get configuration for a specific dataset"""
    datasets = {
        "hydroclimatic": HYDROCLIMATIC_DATASETS,
        "drought": DROUGHT_INDICES,
        "thematic": THEMATIC_MAPS,
        "climate_services": CLIMATE_SERVICES,
    }
    return datasets.get(dataset_category, {}).get(dataset_name, None)

def get_all_datasets():
    """Get all available datasets"""
    return {
        "Hydro-climatic": list(HYDROCLIMATIC_DATASETS.keys()),
        "Drought Indices": list(DROUGHT_INDICES.keys()),
        "Thematic Maps": list(THEMATIC_MAPS.keys()),
        "Climate Services": list(CLIMATE_SERVICES.keys()),
    }
