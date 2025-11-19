"""
Pilot area configurations for ABCDryBASIN project
Contains coordinates, boundaries, and metadata for each pilot area
"""

PILOT_AREAS = {
    "Egypt": {
        "name": "Egypt",
        "center": [26.8206, 30.8025],  # Cairo region
        "zoom": 6,
        "bounds": [[22.0, 25.0], [31.5, 37.0]],
        "description": "Egyptian pilot area focusing on Nile Delta and desert regions",
        "demo_sites": [
            {"name": "Site 1", "lat": 30.0, "lon": 31.2, "type": "water_harvesting"},
            {"name": "Site 2", "lat": 29.5, "lon": 30.8, "type": "soil_enrichment"}
        ]
    },
    "Ethiopia": {
        "name": "Ethiopia",
        "center": [9.145, 40.489],  # Addis Ababa
        "zoom": 6,
        "bounds": [[3.0, 33.0], [15.0, 48.0]],
        "description": "Ethiopian highlands and semi-arid regions",
        "demo_sites": [
            {"name": "Site 1", "lat": 9.5, "lon": 40.0, "type": "intercropping"},
            {"name": "Site 2", "lat": 10.0, "lon": 39.5, "type": "erosion_control"}
        ]
    },
    "Jordan": {
        "name": "Jordan",
        "center": [31.9454, 35.9284],  # Amman
        "zoom": 7,
        "bounds": [[29.0, 34.5], [33.5, 39.5]],
        "description": "Arid and semi-arid regions of Jordan",
        "demo_sites": [
            {"name": "Site 1", "lat": 32.0, "lon": 36.0, "type": "water_harvesting"},
            {"name": "Site 2", "lat": 31.5, "lon": 36.5, "type": "soil_enrichment"}
        ]
    },
    "Lebanon": {
        "name": "Lebanon",
        "center": [33.8547, 35.8623],  # Beirut
        "zoom": 8,
        "bounds": [[33.0, 35.0], [34.7, 36.7]],
        "description": "Mediterranean climate with water stress challenges",
        "demo_sites": [
            {"name": "Site 1", "lat": 33.9, "lon": 35.5, "type": "intercropping"},
            {"name": "Site 2", "lat": 33.5, "lon": 35.9, "type": "water_harvesting"}
        ]
    },
    "Nigeria": {
        "name": "Nigeria",
        "center": [9.0820, 8.6753],  # Abuja
        "zoom": 6,
        "bounds": [[4.0, 2.5], [14.0, 15.0]],
        "description": "Sahelian zone and semi-arid northern regions",
        "demo_sites": [
            {"name": "Site 1", "lat": 10.0, "lon": 8.0, "type": "soil_enrichment"},
            {"name": "Site 2", "lat": 11.5, "lon": 9.0, "type": "erosion_control"}
        ]
    },
    "Tunisia": {
        "name": "Tunisia",
        "center": [33.8869, 9.5375],  # Tunis
        "zoom": 6,
        "bounds": [[30.0, 7.5], [37.5, 12.0]],
        "description": "Mediterranean and arid southern regions",
        "demo_sites": [
            {"name": "Site 1", "lat": 34.0, "lon": 9.0, "type": "water_harvesting"},
            {"name": "Site 2", "lat": 35.0, "lon": 10.0, "type": "intercropping"}
        ]
    },
    "Yemen": {
        "name": "Yemen",
        "center": [15.5527, 48.5164],  # Sana'a
        "zoom": 6,
        "bounds": [[12.0, 42.5], [19.0, 54.5]],
        "description": "Arid regions with severe water scarcity",
        "demo_sites": [
            {"name": "Site 1", "lat": 15.0, "lon": 44.0, "type": "water_harvesting"},
            {"name": "Site 2", "lat": 14.5, "lon": 45.0, "type": "soil_enrichment"}
        ]
    }
}

# Living Lab intervention types
INTERVENTION_TYPES = {
    "soil_enrichment": {
        "name": "Soil Enrichment",
        "color": "#8B4513",
        "icon": "🌱"
    },
    "intercropping": {
        "name": "Intercropping",
        "color": "#228B22",
        "icon": "🌾"
    },
    "water_harvesting": {
        "name": "Water Harvesting",
        "color": "#4682B4",
        "icon": "💧"
    },
    "erosion_control": {
        "name": "Erosion Control",
        "color": "#CD853F",
        "icon": "🛡️"
    }
}

def get_pilot_area_list():
    """Return list of pilot area names"""
    return list(PILOT_AREAS.keys())

def get_pilot_area_info(area_name):
    """Get information for a specific pilot area"""
    return PILOT_AREAS.get(area_name, None)

def get_all_demo_sites():
    """Get all demo sites across all pilot areas"""
    all_sites = []
    for area_name, area_info in PILOT_AREAS.items():
        for site in area_info.get("demo_sites", []):
            site_with_area = site.copy()
            site_with_area["pilot_area"] = area_name
            all_sites.append(site_with_area)
    return all_sites
