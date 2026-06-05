"""
Climate Services GEE tile functions for the Data Explorer.

Each cs_tile_* function:
  - Accepts only JSON-serialisable args (strings / ints) so st.cache_data works.
  - Returns a folium-compatible tile URL string, or None on failure.
  - Clips the image to the Ichkeul AOI to keep GEE compute within free-tier quota.
  - Is cached for 1 hour (ttl=3600).

Adding WaPOR AETI later
-----------------------
1.  Upload WaPOR L2 GeoTIFFs to your GEE project:
        earthengine upload imageCollection \\
            --asset_id projects/abcdrybasin/assets/WaPOR_L2_AETI_Tunisia ...
2.  In config/datasets.py set CLIMATE_SERVICES["ET_MODIS"]["id"] to that asset path.
3.  The band/scale/vis_params structure here stays the same.
"""

import ee
import streamlit as st
from datetime import datetime, timedelta
from typing import Optional, Tuple

from config.datasets import CLIMATE_SERVICES, AREAS_OF_INTEREST, WAPOR_LAYERS


# ---------------------------------------------------------------------------
# AOI helper
# ---------------------------------------------------------------------------

def get_ichkeul_aoi() -> ee.Geometry:
    """
    Return the Ichkeul Basin AOI as an ee.Geometry.

    Uses the uploaded GEE asset if 'gee_asset_path' is set in
    AREAS_OF_INTEREST["Ichkeul_Tunisia"], otherwise falls back to the
    approximate bounding box.  Swap in the real boundary by uploading a
    GeoJSON/shapefile to GEE and setting gee_asset_path in datasets.py.
    """
    cfg = AREAS_OF_INTEREST["Ichkeul_Tunisia"]
    if cfg.get("gee_asset_path"):
        return ee.FeatureCollection(cfg["gee_asset_path"]).geometry()
    b = cfg["bbox"]
    return ee.Geometry.Rectangle([b["west"], b["south"], b["east"], b["north"]])


def get_country_aoi(country: str) -> ee.Geometry:
    """
    Boundary for *country* (FAO GAUL) with a graceful fallback.

    Falls back to the Ichkeul AOI only if the country can't be resolved, so the
    map still shows something rather than erroring.
    """
    from modules.gee_data import create_country_geometry
    geom = create_country_geometry(country)
    return geom if geom is not None else get_ichkeul_aoi()


# ---------------------------------------------------------------------------
# Date window helper
# ---------------------------------------------------------------------------

def cs_default_window(layer_key: str) -> Tuple[str, str]:
    """
    Return (start_str, end_str) using the layer's default_days window
    ending at today (UTC).  Keeps requests short to protect free-tier quota.
    """
    days  = CLIMATE_SERVICES[layer_key].get("default_days", 30)
    end   = datetime.utcnow()
    start = end - timedelta(days=days)
    return start.strftime("%Y-%m-%d"), end.strftime("%Y-%m-%d")


# ---------------------------------------------------------------------------
# Cached GEE tile functions
# ---------------------------------------------------------------------------

@st.cache_data(ttl=3600, show_spinner=False)
def cs_tile_lst(start_str: str, end_str: str, country: str = "Tunisia") -> Optional[str]:
    """
    Land Surface Temperature tile URL.
    Source: MODIS MOD11A2 v061 — 1 km, 8-day composite.
    Raw band is in Kelvin × 50; vis_params are in raw units.
    """
    try:
        cfg = CLIMATE_SERVICES["LST"]
        aoi = get_country_aoi(country)
        img = (
            ee.ImageCollection(cfg["id"])
            .filterDate(start_str, end_str)
            .select(cfg["band"])
            .mean()
            .clip(aoi)
        )
        return img.getMapId(cfg["vis_params"])["tile_fetcher"].url_format
    except Exception:
        return None


@st.cache_data(ttl=3600, show_spinner=False)
def cs_tile_et(start_str: str, end_str: str, country: str = "Tunisia") -> Optional[str]:
    """
    Actual Evapotranspiration tile URL.
    Source: MODIS MOD16A2GF v061 — 500 m, 8-day gap-filled.
    WaPOR AETI substitute; see WAPOR_STATUS in config/datasets.py.
    """
    try:
        cfg = CLIMATE_SERVICES["ET_MODIS"]
        aoi = get_country_aoi(country)
        img = (
            ee.ImageCollection(cfg["id"])
            .filterDate(start_str, end_str)
            .select(cfg["band"])
            .mean()
            .clip(aoi)
        )
        return img.getMapId(cfg["vis_params"])["tile_fetcher"].url_format
    except Exception:
        return None


@st.cache_data(ttl=3600, show_spinner=False)
def cs_tile_npp(country: str = "Tunisia") -> Optional[str]:
    """
    Net Primary Productivity tile URL.
    Source: MODIS MOD17A3HGF v061 — 500 m, annual.
    Always uses the most-recent available year (dataset has ~1-year lag).
    """
    try:
        cfg = CLIMATE_SERVICES["NPP"]
        aoi = get_country_aoi(country)
        img = (
            ee.ImageCollection(cfg["id"])
            .select(cfg["band"])
            .sort("system:time_start", False)
            .first()
            .clip(aoi)
        )
        return img.getMapId(cfg["vis_params"])["tile_fetcher"].url_format
    except Exception:
        return None


@st.cache_data(ttl=3600, show_spinner=False)
def cs_tile_chirps_anomaly(start_str: str, end_str: str, country: str = "Tunisia") -> Optional[str]:
    """
    CHIRPS rainfall anomaly tile URL.

    Anomaly = mean(daily precip in [start_str, end_str])
            − mean(daily precip for the same calendar months, 1981-2010 baseline)

    Red tones → drier than normal; blue tones → wetter than normal.
    GEE calendarRange filter handles month selection efficiently.
    """
    try:
        cfg     = CLIMATE_SERVICES["CHIRPS_ANOMALY"]
        aoi     = get_country_aoi(country)
        chirps  = ee.ImageCollection(cfg["id"]).select(cfg["band"])

        current  = chirps.filterDate(start_str, end_str).mean()

        start_dt = datetime.strptime(start_str, "%Y-%m-%d")
        end_dt   = datetime.strptime(end_str,   "%Y-%m-%d")
        m_start  = min(start_dt.month, end_dt.month)
        m_end    = max(start_dt.month, end_dt.month)

        # Long-term baseline: same calendar months, 1981-2010
        baseline = (
            chirps
            .filterDate("1981-01-01", "2010-12-31")
            .filter(ee.Filter.calendarRange(m_start, m_end, "month"))
            .mean()
        )

        anomaly = current.subtract(baseline).clip(aoi)
        return anomaly.getMapId(cfg["vis_params"])["tile_fetcher"].url_format
    except Exception:
        return None


@st.cache_data(ttl=3600, show_spinner=False)
def cs_tile_soil_moisture(start_str: str, end_str: str, country: str = "Tunisia") -> Optional[str]:
    """
    Soil moisture tile URL.
    Source: SMAP SPL3SMP_E — ~9 km, daily.
    Uses v006 for dates ≥ 2023-12-04, v005 for older dates (historical fallback).
    """
    try:
        cfg      = CLIMATE_SERVICES["SOIL_MOISTURE"]
        aoi      = get_country_aoi(country)
        V6_START = datetime(2023, 12, 4)
        start_dt = datetime.strptime(start_str, "%Y-%m-%d")

        col_id = cfg["id"] if start_dt >= V6_START else cfg["id_historical"]
        img = (
            ee.ImageCollection(col_id)
            .filterDate(start_str, end_str)
            .select(cfg["band"])
            .mean()
            .clip(aoi)
        )
        return img.getMapId(cfg["vis_params"])["tile_fetcher"].url_format
    except Exception:
        return None


# WaPOR is published dekadally in GEE. Monthly / Annual are derived from the
# dekadal "mean daily rate" by a constant factor (≈ days per period), so the
# displayed total is the representative amount for that period.
_WAPOR_RES = {
    "Dekadal": (1.0,    "/day"),     # native: mean daily rate
    "Monthly": (30.44,  "/month"),   # mean-daily × ~days in a month
    "Annual":  (365.25, "/year"),    # mean-daily × ~days in a year
}


def _wapor_resolve(product: str, resolution: str):
    """Return (cfg, factor, unit, vmin, vmax, palette) for a product at the
    requested temporal resolution. vmin/vmax/unit are scaled from the dekadal
    (per-day) base so the legend and tile match."""
    cfg = WAPOR_LAYERS[product]
    factor, suffix = _WAPOR_RES.get(resolution, (1.0, "/day"))
    base_unit = cfg.get("units", "")
    unit = base_unit.replace("/day", suffix) if "/day" in base_unit else base_unit
    vp = cfg["vis_params"]
    return (cfg, factor, unit,
            vp["min"] * factor, vp["max"] * factor, vp.get("palette", []))


def wapor_legend(product: str, resolution: str) -> dict:
    """Legend metadata (unit, min, max, palette) for a WaPOR product/resolution."""
    _cfg, _f, unit, vmin, vmax, palette = _wapor_resolve(product, resolution)
    return {"unit": unit, "min": vmin, "max": vmax, "palette": palette}


@st.cache_data(ttl=3600, show_spinner=False)
def cs_tile_wapor(product: str, level: str, country: str,
                  start_str: str, end_str: str,
                  resolution: str = "Dekadal") -> Optional[str]:
    """
    WaPOR v3 tile URL for a product ("AETI" / "NPP" / "RET") at Level 1 or 2,
    averaged over [start_str, end_str] and clipped to the selected country.

    - Level 1 ("L1") uses the public GEE dekadal collection (FAO/WAPOR/.../*_D).
    - Level 2 ("L2") uses WAPOR_LAYERS[product]["l2_id"]; returns None when that
      is not configured (so the page can show a note).
    - `resolution` ("Dekadal"/"Monthly"/"Annual") rescales the dekadal mean-daily
      rate to a per-month / per-year amount (GEE has only dekadal WaPOR).

    Averages all images in the date window (falls back to the single latest
    image when the window is empty, e.g. discontinued NPP), applies the band
    scale factor × period factor, and clips to the country. Returns a tile URL.
    """
    try:
        cfg, factor, unit, vmin, vmax, palette = _wapor_resolve(product, resolution)
        if level == "L2":
            col_id, band = cfg.get("l2_id", ""), cfg.get("l2_band", "")
            if not col_id:
                return None
        else:
            col_id, band = cfg["l1_id"], cfg["l1_band"]

        aoi = get_country_aoi(country)
        col = ee.ImageCollection(col_id).select(band)
        window = col.filterDate(start_str, end_str)

        img = ee.Image(ee.Algorithms.If(
            window.size().gt(0),
            window.mean(),
            col.sort("system:time_start", False).first(),
        ))
        img = img.multiply(cfg["scale_factor"] * factor).clip(aoi).rename("v")

        # Data-driven stretch: 2nd–98th percentile of the actual window over the
        # AOI, so the colours and legend reflect the real values for these dates.
        try:
            _stats = img.reduceRegion(
                reducer=ee.Reducer.percentile([2, 98]),
                geometry=aoi, scale=1000, maxPixels=int(1e9), bestEffort=True,
            ).getInfo() or {}
            _lo, _hi = _stats.get("v_p2"), _stats.get("v_p98")
            if _lo is not None and _hi is not None and float(_hi) > float(_lo):
                vmin, vmax = float(_lo), float(_hi)
        except Exception:
            pass  # keep the static fallback range

        vis = {"min": vmin, "max": vmax, "palette": palette}
        url = img.getMapId(vis)["tile_fetcher"].url_format
        return {"url": url, "vmin": vmin, "vmax": vmax, "unit": unit, "palette": palette}
    except Exception:
        return None
