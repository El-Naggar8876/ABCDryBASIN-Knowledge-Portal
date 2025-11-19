# Installation Guide

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Google Earth Engine account with service account credentials

## Step 1: Clone the Repository

```bash
git clone https://github.com/your-org/ABCDryBASIN-Knowledge-Portal.git
cd ABCDryBASIN-Knowledge-Portal
```

## Step 2: Create a Virtual Environment

### Windows
```powershell
python -m venv venv
venv\Scripts\activate
```

### Linux/Mac
```bash
python3 -m venv venv
source venv/bin/activate
```

## Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 4: Configure Google Earth Engine Credentials

1. Ensure you have your GEE service account credentials
2. The credentials should already be in `.streamlit/secrets.toml`
3. If not, create the file and add your credentials (see README.md for format)

**Important:** Never commit the `secrets.toml` file to version control!

## Step 5: Run the Dashboard

```bash
streamlit run app.py
```

The dashboard will open automatically in your default web browser at `http://localhost:8501`

## Step 6: Verify Installation

1. Check that the dashboard loads without errors
2. Verify Google Earth Engine connection in the status message
3. Try selecting different pilot areas from the sidebar
4. Navigate through different pages to ensure all features work

## Troubleshooting

### GEE Authentication Error

If you see "Failed to connect to Google Earth Engine":
- Verify credentials in `.streamlit/secrets.toml` are correct
- Check that the service account has Earth Engine API enabled
- Ensure your service account email is properly formatted

### Module Import Errors

If you see import errors:
```bash
pip install --upgrade -r requirements.txt
```

### Port Already in Use

If port 8501 is already in use:
```bash
streamlit run app.py --server.port 8502
```

### Slow Loading

First-time loading may be slow due to:
- GEE authentication
- Initial data loading
- Caching setup

Subsequent loads will be faster due to Streamlit's caching.

## Production Deployment

### Streamlit Cloud

1. Push your code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your repository
4. Add secrets in Streamlit Cloud settings (copy from `.streamlit/secrets.toml`)
5. Deploy!

### Docker Deployment

A `Dockerfile` can be created for containerized deployment:

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py"]
```

Build and run:
```bash
docker build -t abcdrybasin-dashboard .
docker run -p 8501:8501 abcdrybasin-dashboard
```

## Environment Variables

For production, you can also use environment variables instead of secrets.toml:

```bash
export GEE_SERVICE_ACCOUNT_EMAIL="your-service-account@project.iam.gserviceaccount.com"
export GEE_PRIVATE_KEY="-----BEGIN PRIVATE KEY-----\n...\n-----END PRIVATE KEY-----"
```

## Support

For installation issues:
- Check the [GitHub Issues](https://github.com/your-org/ABCDryBASIN-Knowledge-Portal/issues)
- Contact: info@abcdrybasin.org
