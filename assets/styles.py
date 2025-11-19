"""
Custom CSS styles for the ABCDryBASIN Dashboard
"""

def get_custom_css():
    """Return custom CSS for the dashboard"""
    return """
    <style>
    /* Main container */
    .main {
        padding: 0rem 1rem;
    }
    
    /* Headers */
    h1 {
        color: #2E86AB;
        font-weight: 700;
        padding-bottom: 0.5rem;
        border-bottom: 3px solid #2E86AB;
    }
    
    h2 {
        color: #1a5276;
        font-weight: 600;
        margin-top: 1.5rem;
    }
    
    h3 {
        color: #34495e;
        font-weight: 600;
    }
    
    /* Cards and containers */
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin: 0.5rem 0;
    }
    
    .info-card {
        background-color: #e7f3ff;
        padding: 1.5rem;
        border-radius: 8px;
        border-left: 5px solid #2196F3;
        margin: 1rem 0;
    }
    
    .success-card {
        background-color: #e8f5e9;
        padding: 1.5rem;
        border-radius: 8px;
        border-left: 5px solid #4CAF50;
        margin: 1rem 0;
    }
    
    .warning-card {
        background-color: #fff3e0;
        padding: 1.5rem;
        border-radius: 8px;
        border-left: 5px solid #FF9800;
        margin: 1rem 0;
    }
    
    .error-card {
        background-color: #ffebee;
        padding: 1.5rem;
        border-radius: 8px;
        border-left: 5px solid #f44336;
        margin: 1rem 0;
    }
    
    /* Metrics */
    [data-testid="stMetricValue"] {
        font-size: 2rem;
        font-weight: bold;
        color: #2E86AB;
    }
    
    [data-testid="stMetricDelta"] {
        font-size: 1rem;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 1rem;
        background-color: #f0f2f6;
        padding: 0.5rem;
        border-radius: 8px;
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 3.5rem;
        padding-left: 2rem;
        padding-right: 2rem;
        background-color: white;
        border-radius: 6px;
        font-weight: 500;
        transition: all 0.3s ease;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background-color: #2E86AB;
        color: white;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: #2E86AB !important;
        color: white !important;
    }
    
    /* Buttons */
    .stButton > button {
        border-radius: 6px;
        font-weight: 500;
        transition: all 0.3s ease;
        border: 2px solid transparent;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.15);
    }
    
    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #2E86AB 0%, #1a5276 100%);
        color: white;
    }
    
    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #f8f9fa 0%, #e9ecef 100%);
    }
    
    [data-testid="stSidebar"] .stSelectbox label,
    [data-testid="stSidebar"] .stCheckbox label {
        font-weight: 500;
        color: #2c3e50;
    }
    
    /* Dataframes */
    .dataframe {
        font-size: 0.9rem;
    }
    
    .dataframe thead tr th {
        background-color: #2E86AB !important;
        color: white !important;
        font-weight: 600;
        padding: 0.75rem !important;
    }
    
    .dataframe tbody tr:hover {
        background-color: #e7f3ff;
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background-color: #f8f9fa;
        border-radius: 6px;
        font-weight: 500;
        padding: 0.75rem;
    }
    
    .streamlit-expanderHeader:hover {
        background-color: #e9ecef;
    }
    
    /* Progress bars */
    .stProgress > div > div > div {
        background-color: #2E86AB;
    }
    
    /* Links */
    a {
        color: #2E86AB;
        text-decoration: none;
        font-weight: 500;
    }
    
    a:hover {
        color: #1a5276;
        text-decoration: underline;
    }
    
    /* Custom classes */
    .highlight-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        margin: 1.5rem 0;
        box-shadow: 0 10px 20px rgba(0, 0, 0, 0.1);
    }
    
    .feature-box {
        background-color: white;
        padding: 1.5rem;
        border-radius: 8px;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        margin: 1rem 0;
        border-top: 4px solid #2E86AB;
        transition: all 0.3s ease;
    }
    
    .feature-box:hover {
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.15);
        transform: translateY(-2px);
    }
    
    .stat-box {
        text-align: center;
        padding: 1.5rem;
        background: white;
        border-radius: 8px;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
    }
    
    .stat-number {
        font-size: 2.5rem;
        font-weight: bold;
        color: #2E86AB;
        display: block;
    }
    
    .stat-label {
        font-size: 0.9rem;
        color: #666;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* Responsive design */
    @media (max-width: 768px) {
        .main {
            padding: 0rem 0.5rem;
        }
        
        .stTabs [data-baseweb="tab"] {
            padding-left: 1rem;
            padding-right: 1rem;
            font-size: 0.9rem;
        }
        
        [data-testid="stMetricValue"] {
            font-size: 1.5rem;
        }
        
        .stat-number {
            font-size: 2rem;
        }
    }
    
    /* Loading spinner */
    .stSpinner > div {
        border-top-color: #2E86AB !important;
    }
    
    /* Tooltips */
    [data-testid="stTooltipIcon"] {
        color: #2E86AB;
    }
    
    /* File uploader */
    [data-testid="stFileUploader"] {
        border: 2px dashed #2E86AB;
        border-radius: 8px;
        padding: 1rem;
    }
    
    /* Download button */
    [data-testid="stDownloadButton"] button {
        background-color: #4CAF50;
        color: white;
    }
    
    [data-testid="stDownloadButton"] button:hover {
        background-color: #45a049;
    }
    
    /* Custom scrollbar */
    ::-webkit-scrollbar {
        width: 10px;
        height: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: #f1f1f1;
    }
    
    ::-webkit-scrollbar-thumb {
        background: #2E86AB;
        border-radius: 5px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: #1a5276;
    }
    
    /* Footer */
    footer {
        visibility: hidden;
    }
    
    footer:after {
        content: 'ABCDryBASIN Knowledge Portal © 2025';
        visibility: visible;
        display: block;
        text-align: center;
        padding: 1rem;
        color: #666;
    }
    </style>
    """
