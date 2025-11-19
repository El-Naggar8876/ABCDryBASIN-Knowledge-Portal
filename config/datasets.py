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

def get_dataset_config(dataset_category, dataset_name):
    """Get configuration for a specific dataset"""
    datasets = {
        "hydroclimatic": HYDROCLIMATIC_DATASETS,
        "drought": DROUGHT_INDICES,
        "thematic": THEMATIC_MAPS
    }
    return datasets.get(dataset_category, {}).get(dataset_name, None)

def get_all_datasets():
    """Get all available datasets"""
    return {
        "Hydro-climatic": list(HYDROCLIMATIC_DATASETS.keys()),
        "Drought Indices": list(DROUGHT_INDICES.keys()),
        "Thematic Maps": list(THEMATIC_MAPS.keys())
    }
