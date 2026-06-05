"""
Google Earth Engine authentication module
Handles authentication using service account credentials
"""

import ee
import streamlit as st

_GEE_PROJECT = "abcdrybasin"

# Fields that must be non-empty in [gee_credentials]
_REQUIRED_FIELDS = ["client_email", "private_key", "project_id"]


def authenticate_gee():
    """
    Authenticate with Google Earth Engine using service account credentials.
    Returns True if authentication successful, False otherwise.
    """
    credentials_dict = {}
    try:
        if "gee_credentials" not in st.secrets:
            st.error(
                "❌ [gee_credentials] section not found in secrets.toml. "
                "Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` "
                "and fill in the fields from your service-account JSON key."
            )
            return False

        credentials_dict = dict(st.secrets["gee_credentials"])

        # Validate required fields before attempting to use them
        missing = [f for f in _REQUIRED_FIELDS if not credentials_dict.get(f)]
        if missing:
            st.error(
                f"❌ Incomplete GEE credentials — missing or empty field(s) in "
                f"[gee_credentials]: **{', '.join(missing)}**. "
                f"Compare `.streamlit/secrets.toml` with `.streamlit/secrets.toml.example`."
            )
            return False

        credentials = ee.ServiceAccountCredentials(
            email=credentials_dict["client_email"],
            key_data=credentials_dict["private_key"],
        )

        # Pass the Cloud project so EE routes all API calls correctly
        ee.Initialize(credentials, project=_GEE_PROJECT)
        return True

    except ee.EEException as e:
        email = credentials_dict.get("client_email", "<unknown>")
        st.error(
            f"❌ Earth Engine rejected the credentials: {e}. "
            f"Ensure service account `{email}` has the **Earth Engine** role "
            f"on Cloud project `{_GEE_PROJECT}`."
        )
        return False

    except KeyError as e:
        st.error(
            f"❌ Missing key in [gee_credentials]: {e}. "
            f"Check `.streamlit/secrets.toml` against `.streamlit/secrets.toml.example`."
        )
        return False

    except Exception as e:
        st.error(f"❌ Unexpected error initialising Google Earth Engine: {e}")
        return False


def check_gee_initialized():
    """
    Check if Google Earth Engine is already initialized.
    Returns True if initialized, False otherwise.
    """
    try:
        ee.Number(1).getInfo()
        return True
    except Exception:
        return False


def initialize_gee():
    """
    Initialize Google Earth Engine for the session.
    No-op if already initialized (avoids re-authenticating on every Streamlit rerun).
    """
    if not check_gee_initialized():
        return authenticate_gee()
    return True


def gee_status_indicator():
    """
    Render a small success badge in the current Streamlit container.
    Intended to be called inside a `with st.sidebar:` block after
    a successful initialize_gee().
    """
    st.success(f"GEE connection: OK ✅  \n`project: {_GEE_PROJECT}`")


@st.cache_resource
def get_gee_project_id():
    """Return the GEE Cloud project ID."""
    return _GEE_PROJECT
