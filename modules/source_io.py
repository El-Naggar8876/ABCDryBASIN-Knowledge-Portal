"""
Source I/O for ABCDryBASIN Knowledge Portal (Stage 10).

Central reader that resolves a logical data sheet to the best available source:

  1. data/<Country>/<Country>.xlsx  — workbook sheet (Excel, preferred)
  2. data/<Country>/<sheet>.csv     — legacy CSV (fallback)
  3. Empty DataFrame                — if neither is present / both unreadable

Public API
----------
load_sheet(country: str, sheet: str) -> pd.DataFrame
    Always returns a DataFrame. String dtype, NaN → "". Columns stripped.
    Never raises. Cached with ttl=300 (cleared by st.cache_data.clear()).
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import streamlit as st

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

DATA_DIR: Path = Path(__file__).parent.parent / "data"


# ---------------------------------------------------------------------------
# Central cached reader
# ---------------------------------------------------------------------------

@st.cache_data(ttl=300)
def load_sheet(country: str, sheet: str) -> pd.DataFrame:
    """
    Return a DataFrame for one logical data sheet for *country*.

    Resolution order (first hit wins):
      1. data/<country>/<country>.xlsx  → sheet named <sheet>  (openpyxl engine)
      2. data/<country>/<sheet>.csv                             (legacy CSV)
      3. empty DataFrame                                        (absent / error)

    Always returns a DataFrame with string dtype, NaN → "", columns stripped.
    Never raises — all parse errors fall through to the next source.
    """
    country_dir = DATA_DIR / country

    # ── 1. Excel workbook ─────────────────────────────────────────────────
    xlsx_path = country_dir / f"{country}.xlsx"
    if xlsx_path.exists():
        try:
            df = pd.read_excel(
                xlsx_path, sheet_name=sheet, dtype=str, engine="openpyxl"
            )
            df = df.fillna("")
            df.columns = [str(c).strip() for c in df.columns]
            return df
        except ValueError:
            pass  # sheet not found in workbook — fall through to CSV
        except Exception:
            pass  # any other parse error — fall through to CSV

    # ── 2. CSV fallback ────────────────────────────────────────────────────
    csv_path = country_dir / f"{sheet}.csv"
    if csv_path.exists():
        try:
            df = pd.read_csv(csv_path, dtype=str)
            df = df.fillna("")
            df.columns = [str(c).strip() for c in df.columns]
            return df
        except Exception:
            pass
        # Retry with python engine for robustness (handles unquoted commas)
        try:
            df = pd.read_csv(
                csv_path, dtype=str, engine="python", on_bad_lines="skip"
            )
            df = df.fillna("")
            df.columns = [str(c).strip() for c in df.columns]
            return df
        except Exception:
            pass

    # ── 3. Nothing found ──────────────────────────────────────────────────
    return pd.DataFrame()
