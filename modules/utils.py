"""
Utility functions for the dashboard
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import streamlit as st

def generate_date_range(start_year=2000, end_year=None):
    """
    Generate a list of dates for date picker
    
    Args:
        start_year: Starting year
        end_year: Ending year (defaults to current year)
    
    Returns:
        Tuple of (start_date, end_date)
    """
    if end_year is None:
        end_year = datetime.now().year
    
    start_date = datetime(start_year, 1, 1)
    end_date = datetime(end_year, 12, 31)
    
    return start_date, end_date

def format_date_for_gee(date):
    """
    Format a datetime object for Google Earth Engine
    
    Args:
        date: datetime object
    
    Returns:
        String in YYYY-MM-DD format
    """
    return date.strftime("%Y-%m-%d")

def create_sample_survey_data(pilot_area):
    """
    Create sample survey data for demonstration
    (In production, this would load from a database)
    
    Args:
        pilot_area: Name of pilot area
    
    Returns:
        Dictionary with survey data
    """
    np.random.seed(hash(pilot_area) % 2**32)
    
    return {
        'poverty_rate': np.random.uniform(20, 60),
        'water_access': np.random.uniform(40, 90),
        'gender_equality_index': np.random.uniform(0.4, 0.8),
        'disease_prevalence': np.random.uniform(5, 25),
        'pollution_index': np.random.uniform(30, 80),
        'household_size': np.random.uniform(4, 8),
        'income_level': np.random.uniform(1000, 5000)
    }

def create_sample_living_lab_data(pilot_area):
    """
    Create sample Living Lab intervention data
    
    Args:
        pilot_area: Name of pilot area
    
    Returns:
        Dictionary with intervention results
    """
    np.random.seed(hash(pilot_area) % 2**32)
    
    return {
        'soil_enrichment': {
            'yield_increase': np.random.uniform(15, 40),
            'soil_organic_matter': np.random.uniform(2, 5),
            'water_retention': np.random.uniform(10, 30)
        },
        'intercropping': {
            'yield_increase': np.random.uniform(10, 35),
            'biodiversity_index': np.random.uniform(0.5, 0.9),
            'pest_reduction': np.random.uniform(20, 50)
        },
        'water_harvesting': {
            'water_saved': np.random.uniform(100, 500),
            'irrigation_efficiency': np.random.uniform(60, 90),
            'crop_water_productivity': np.random.uniform(0.8, 1.5)
        },
        'erosion_control': {
            'soil_loss_reduction': np.random.uniform(40, 80),
            'vegetation_cover': np.random.uniform(50, 85),
            'runoff_reduction': np.random.uniform(30, 70)
        }
    }

def create_sample_vulnerability_data():
    """
    Create sample vulnerability index data for all pilot areas
    
    Returns:
        pandas DataFrame with vulnerability scores
    """
    pilot_areas = ['Egypt', 'Ethiopia', 'Jordan', 'Lebanon', 'Nigeria', 'Tunisia', 'Yemen']
    
    data = []
    for area in pilot_areas:
        np.random.seed(hash(area) % 2**32)
        data.append({
            'Pilot Area': area,
            'SVI': np.random.uniform(0.3, 0.8),
            'MSRRI': np.random.uniform(0.2, 0.7),
            'Drought Risk': np.random.uniform(0.4, 0.9),
            'Climate Vulnerability': np.random.uniform(0.3, 0.8)
        })
    
    return pd.DataFrame(data)

def create_sample_swot_data(pilot_area):
    """
    Create sample SWOT analysis data
    
    Args:
        pilot_area: Name of pilot area
    
    Returns:
        Dictionary with SWOT components
    """
    swot_templates = {
        'Egypt': {
            'Strengths': ['Strong agricultural tradition', 'Government support', 'Research institutions'],
            'Weaknesses': ['Water scarcity', 'Limited funding', 'Climate change impacts'],
            'Opportunities': ['Technology adoption', 'Regional cooperation', 'Youth engagement'],
            'Threats': ['Population growth', 'Political instability', 'Resource competition']
        },
        'Ethiopia': {
            'Strengths': ['Rich indigenous knowledge', 'Community participation', 'Biodiversity'],
            'Weaknesses': ['Infrastructure gaps', 'Limited resources', 'Poverty'],
            'Opportunities': ['International support', 'Agricultural potential', 'Renewable energy'],
            'Threats': ['Drought frequency', 'Land degradation', 'Conflicts']
        }
    }
    
    # Default template for areas not explicitly defined
    default = {
        'Strengths': ['Local knowledge', 'Community engagement', 'Natural resources'],
        'Weaknesses': ['Limited infrastructure', 'Funding constraints', 'Climate impacts'],
        'Opportunities': ['Technology transfer', 'Capacity building', 'Policy support'],
        'Threats': ['Climate change', 'Resource depletion', 'Socioeconomic challenges']
    }
    
    return swot_templates.get(pilot_area, default)

def calculate_trend(data_series):
    """
    Calculate trend (increasing/decreasing/stable) from a data series
    
    Args:
        data_series: pandas Series or list of values
    
    Returns:
        String indicating trend direction
    """
    if len(data_series) < 2:
        return "Insufficient data"
    
    # Simple linear regression
    x = np.arange(len(data_series))
    y = np.array(data_series)
    
    # Remove NaN values
    mask = ~np.isnan(y)
    if np.sum(mask) < 2:
        return "Insufficient data"
    
    x = x[mask]
    y = y[mask]
    
    slope = np.polyfit(x, y, 1)[0]
    
    if abs(slope) < 0.01 * np.mean(y):
        return "Stable"
    elif slope > 0:
        return "Increasing"
    else:
        return "Decreasing"

def format_large_number(num):
    """
    Format large numbers with appropriate suffixes
    
    Args:
        num: Number to format
    
    Returns:
        Formatted string
    """
    if num >= 1e9:
        return f"{num/1e9:.2f}B"
    elif num >= 1e6:
        return f"{num/1e6:.2f}M"
    elif num >= 1e3:
        return f"{num/1e3:.2f}K"
    else:
        return f"{num:.2f}"

@st.cache_data(ttl=3600)
def load_cached_data(data_type, **kwargs):
    """
    Cache data loading to improve performance
    
    Args:
        data_type: Type of data to load
        **kwargs: Additional parameters
    
    Returns:
        Loaded data
    """
    # This is a placeholder for actual data loading
    # In production, implement actual data loading logic
    return None

def create_download_link(df, filename, file_format='csv'):
    """
    Create a download link for DataFrame
    
    Args:
        df: pandas DataFrame
        filename: Name for downloaded file
        file_format: Format (csv, excel)
    
    Returns:
        Download link HTML
    """
    if file_format == 'csv':
        data = df.to_csv(index=False)
        mime_type = 'text/csv'
    elif file_format == 'excel':
        data = df.to_excel(index=False)
        mime_type = 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    else:
        return None
    
    return data, mime_type
