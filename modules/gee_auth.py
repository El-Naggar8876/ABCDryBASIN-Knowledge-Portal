"""
Google Earth Engine authentication module
Handles authentication using service account credentials
"""

import ee
import streamlit as st
import json
from pathlib import Path

def authenticate_gee():
    """
    Authenticate with Google Earth Engine using service account credentials
    Returns True if authentication successful, False otherwise
    """
    try:
        # Try to get credentials from Streamlit secrets
        if "gee_credentials" in st.secrets:
            credentials_dict = dict(st.secrets["gee_credentials"])
            
            # Create a service account credentials object
            credentials = ee.ServiceAccountCredentials(
                email=credentials_dict["client_email"],
                key_data=credentials_dict["private_key"]
            )
            
            # Initialize Earth Engine with credentials
            ee.Initialize(credentials)
            
            return True
        else:
            st.error("GEE credentials not found in secrets.toml")
            return False
            
    except Exception as e:
        st.error(f"Failed to authenticate with Google Earth Engine: {str(e)}")
        return False

def check_gee_initialized():
    """
    Check if Google Earth Engine is initialized
    Returns True if initialized, False otherwise
    """
    try:
        # Try a simple operation to check if initialized
        ee.Number(1).getInfo()
        return True
    except:
        return False

def initialize_gee():
    """
    Initialize Google Earth Engine for the session
    Uses Streamlit caching to avoid re-authentication
    """
    if not check_gee_initialized():
        return authenticate_gee()
    return True

@st.cache_resource
def get_gee_project_id():
    """Get the GEE project ID from secrets"""
    try:
        return st.secrets["gee_credentials"]["project_id"]
    except:
        return None
