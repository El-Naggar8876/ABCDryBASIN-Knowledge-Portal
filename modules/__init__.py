"""
Modules package for ABCDryBASIN Knowledge Portal
Core functionality modules
"""

from .gee_auth import initialize_gee, authenticate_gee, check_gee_initialized, get_gee_project_id
from .utils import (
    generate_date_range,
    format_date_for_gee,
    calculate_trend,
    format_large_number
)

__all__ = [
    'initialize_gee',
    'authenticate_gee',
    'check_gee_initialized',
    'get_gee_project_id',
    'generate_date_range',
    'format_date_for_gee',
    'calculate_trend',
    'format_large_number'
]
