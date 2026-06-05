"""
Google Earth Engine data fetching module
Functions to retrieve and process GEE datasets
"""

import ee
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from config.datasets import (
    HYDROCLIMATIC_DATASETS,
    DROUGHT_INDICES,
    THEMATIC_MAPS
)

# FAO GAUL 2015 admin-0 country-name overrides (display name -> ADM0_NAME).
# Most names match exactly; add an entry here only if a country fails to clip.
_GAUL_NAME = {
    # "Egypt": "Egypt",  # example override slot
}


def create_country_geometry(country_name):
    """
    Return the country's real boundary as an ee.Geometry from FAO GAUL 2015.

    Returns None when the name is not found, so callers can fall back to a
    bounding-box rectangle. Uses the simplified 500 m boundaries for speed.

    Args:
        country_name: Display name of the pilot country (e.g. "Tunisia").

    Returns:
        ee.Geometry or None
    """
    try:
        adm0 = _GAUL_NAME.get(country_name, country_name)
        fc = (
            ee.FeatureCollection("FAO/GAUL_SIMPLIFIED_500m/2015/level0")
            .filter(ee.Filter.eq("ADM0_NAME", adm0))
        )
        if fc.size().getInfo() == 0:
            return None
        return fc.geometry()
    except Exception as e:
        print(f"create_country_geometry error: {str(e)}")
        return None


def get_precipitation_data(region, start_date, end_date, dataset="CHIRPS"):
    """
    Fetch precipitation data for a region and date range
    
    Args:
        region: ee.Geometry object
        start_date: Start date (YYYY-MM-DD)
        end_date: End date (YYYY-MM-DD)
        dataset: Dataset name (CHIRPS, TRMM)
    
    Returns:
        ee.ImageCollection
    """
    try:
        config = HYDROCLIMATIC_DATASETS[dataset]
        collection = (ee.ImageCollection(config["id"])
                     .filterDate(start_date, end_date)
                     .filterBounds(region))
        return collection
    except Exception as e:
        print(f"Error fetching precipitation data: {str(e)}")
        return None

def get_temperature_data(region, start_date, end_date):
    """
    Fetch ERA5 temperature data
    
    Args:
        region: ee.Geometry object
        start_date: Start date (YYYY-MM-DD)
        end_date: End date (YYYY-MM-DD)
    
    Returns:
        ee.ImageCollection
    """
    try:
        config = HYDROCLIMATIC_DATASETS["ERA5"]
        collection = (ee.ImageCollection(config["id"])
                     .filterDate(start_date, end_date)
                     .filterBounds(region))
        return collection
    except Exception as e:
        print(f"Error fetching temperature data: {str(e)}")
        return None

def get_ndvi_data(region, start_date, end_date):
    """
    Fetch MODIS NDVI data
    
    Args:
        region: ee.Geometry object
        start_date: Start date (YYYY-MM-DD)
        end_date: End date (YYYY-MM-DD)
    
    Returns:
        ee.ImageCollection
    """
    try:
        config = DROUGHT_INDICES["NDVI"]
        collection = (ee.ImageCollection(config["id"])
                     .filterDate(start_date, end_date)
                     .filterBounds(region)
                     .select(config["band"]))
        return collection
    except Exception as e:
        print(f"Error fetching NDVI data: {str(e)}")
        return None

def calculate_vci(ndvi_collection, historical_start="2000-01-01"):
    """
    Calculate Vegetation Condition Index from NDVI
    VCI = ((NDVI - NDVI_min) / (NDVI_max - NDVI_min)) * 100
    
    Args:
        ndvi_collection: ee.ImageCollection of NDVI
        historical_start: Start date for historical baseline
    
    Returns:
        ee.ImageCollection of VCI
    """
    try:
        # Get historical NDVI for min/max calculation
        historical = ndvi_collection.filterDate(historical_start, datetime.now().strftime("%Y-%m-%d"))
        
        # Calculate min and max NDVI
        ndvi_min = historical.min()
        ndvi_max = historical.max()
        
        # Calculate VCI for each image
        def calc_vci(image):
            vci = (image.subtract(ndvi_min).divide(ndvi_max.subtract(ndvi_min)).multiply(100))
            return vci.copyProperties(image, image.propertyNames())
        
        vci_collection = ndvi_collection.map(calc_vci)
        return vci_collection
    except Exception as e:
        print(f"Error calculating VCI: {str(e)}")
        return None

def get_time_series(image_collection, region, band_name, scale=1000):
    """
    Extract time series data from an image collection
    
    Args:
        image_collection: ee.ImageCollection
        region: ee.Geometry object
        band_name: Name of the band to extract
        scale: Scale in meters
    
    Returns:
        pandas DataFrame with date and values
    """
    try:
        def extract_value(image):
            # Calculate mean value over region
            stats = image.reduceRegion(
                reducer=ee.Reducer.mean(),
                geometry=region,
                scale=scale,
                maxPixels=1e9
            )
            
            # Get the date
            date = ee.Date(image.get('system:time_start')).format('YYYY-MM-dd')
            
            return ee.Feature(None, {
                'date': date,
                'value': stats.get(band_name)
            })
        
        # Map over collection
        features = image_collection.map(extract_value)
        
        # Convert to pandas DataFrame
        feature_list = features.getInfo()['features']
        
        data = []
        for f in feature_list:
            props = f['properties']
            data.append({
                'date': props['date'],
                'value': props['value']
            })
        
        df = pd.DataFrame(data)
        df['date'] = pd.to_datetime(df['date'])
        df = df.sort_values('date')
        
        return df
        
    except Exception as e:
        print(f"Error extracting time series: {str(e)}")
        return pd.DataFrame()

def get_thematic_layer(layer_name, region):
    """
    Get a thematic map layer
    
    Args:
        layer_name: Name of the layer (LANDCOVER, SOIL, ELEVATION, POPULATION)
        region: ee.Geometry object
    
    Returns:
        ee.Image
    """
    try:
        config = THEMATIC_MAPS[layer_name]
        
        if layer_name == "LANDCOVER":
            # Get most recent land cover
            image = ee.ImageCollection(config["id"]).first().select(config["band"])
        elif layer_name == "POPULATION":
            # Get most recent population data
            image = ee.ImageCollection(config["id"]).first().select(config["band"])
        else:
            # Single image datasets
            image = ee.Image(config["id"]).select(config["band"])
        
        return image.clip(region)
        
    except Exception as e:
        print(f"Error fetching thematic layer: {str(e)}")
        return None

def create_region_geometry(bounds):
    """
    Create an ee.Geometry.Rectangle from bounds
    
    Args:
        bounds: [[min_lat, min_lon], [max_lat, max_lon]]
    
    Returns:
        ee.Geometry.Rectangle
    """
    try:
        return ee.Geometry.Rectangle([
            bounds[0][1],  # min_lon
            bounds[0][0],  # min_lat
            bounds[1][1],  # max_lon
            bounds[1][0]   # max_lat
        ])
    except Exception as e:
        print(f"Error creating geometry: {str(e)}")
        return None

def get_image_url(image, vis_params, region):
    """
    Get a URL for displaying an ee.Image as a tile layer
    
    Args:
        image: ee.Image
        vis_params: Visualization parameters dict
        region: ee.Geometry object
    
    Returns:
        URL string
    """
    try:
        map_id = image.getMapId(vis_params)
        return map_id['tile_fetcher'].url_format
    except Exception as e:
        print(f"Error getting image URL: {str(e)}")
        return None

def calculate_drought_statistics(region, start_date, end_date):
    """
    Calculate drought statistics for a region
    
    Args:
        region: ee.Geometry object
        start_date: Start date (YYYY-MM-DD)
        end_date: End date (YYYY-MM-DD)
    
    Returns:
        Dictionary with drought metrics
    """
    try:
        # Get precipitation data
        precip = get_precipitation_data(region, start_date, end_date, "CHIRPS")
        
        # Get NDVI data
        ndvi = get_ndvi_data(region, start_date, end_date)
        
        # Calculate statistics
        precip_mean = precip.select('precipitation').mean().reduceRegion(
            reducer=ee.Reducer.mean(),
            geometry=region,
            scale=5566,
            maxPixels=1e9
        ).getInfo()
        
        ndvi_mean = ndvi.mean().reduceRegion(
            reducer=ee.Reducer.mean(),
            geometry=region,
            scale=1000,
            maxPixels=1e9
        ).getInfo()
        
        return {
            'mean_precipitation': precip_mean.get('precipitation', 0),
            'mean_ndvi': ndvi_mean.get('NDVI', 0) / 10000.0,  # Scale factor
            'period': f"{start_date} to {end_date}"
        }
        
    except Exception as e:
        print(f"Error calculating drought statistics: {str(e)}")
        return {}
