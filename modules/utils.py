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
