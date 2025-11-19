"""
Configuration package for ABCDryBASIN Knowledge Portal
Contains pilot area and dataset configurations
"""

from .pilot_areas import (
    PILOT_AREAS,
    INTERVENTION_TYPES,
    get_pilot_area_list,
    get_pilot_area_info,
    get_all_demo_sites
)

from .datasets import (
    HYDROCLIMATIC_DATASETS,
    DROUGHT_INDICES,
    THEMATIC_MAPS,
    CLIMATE_SCENARIOS,
    get_dataset_config,
    get_all_datasets
)

__all__ = [
    'PILOT_AREAS',
    'INTERVENTION_TYPES',
    'get_pilot_area_list',
    'get_pilot_area_info',
    'get_all_demo_sites',
    'HYDROCLIMATIC_DATASETS',
    'DROUGHT_INDICES',
    'THEMATIC_MAPS',
    'CLIMATE_SCENARIOS',
    'get_dataset_config',
    'get_all_datasets'
]
