# Streamlit Cloud Deployment Guide

## Prerequisites
1. GitHub account with this repository pushed
2. Streamlit Cloud account (sign up at https://streamlit.io/cloud)
3. Google Earth Engine service account credentials

## Deployment Steps

### 1. Push Your Code to GitHub
```bash
git add .
git commit -m "Prepare for Streamlit Cloud deployment"
git push origin main
```

### 2. Deploy on Streamlit Cloud

1. Go to https://share.streamlit.io/
2. Click "New app"
3. Select your repository: `El-Naggar8876/ABCDryBASIN-Knowledge-Portal`
4. Set the main file path: `app.py`
5. Click "Deploy"

### 3. Add Secrets in Streamlit Cloud

**Important:** Do NOT commit your `.streamlit/secrets.toml` file to GitHub!

In the Streamlit Cloud dashboard:

1. Click on your app
2. Go to "Settings" → "Secrets"
3. Copy and paste the entire content of your local `.streamlit/secrets.toml` file:

```toml
[gee_credentials]
type = "service_account"
project_id = "steel-sonar-428908-v8"
private_key_id = "YOUR_PRIVATE_KEY_ID"
private_key = """-----BEGIN PRIVATE KEY-----
YOUR_PRIVATE_KEY_CONTENT_HERE
-----END PRIVATE KEY-----"""
client_email = "YOUR_SERVICE_ACCOUNT_EMAIL"
client_id = "YOUR_CLIENT_ID"
auth_uri = "https://accounts.google.com/o/oauth2/auth"
token_uri = "https://oauth2.googleapis.com/token"
auth_provider_x509_cert_url = "https://www.googleapis.com/oauth2/v1/certs"
client_x509_cert_url = "YOUR_CERT_URL"
```

4. Click "Save"

### 4. Advanced Settings (Optional)

In Streamlit Cloud settings:

- **Python version**: 3.12
- **Main file path**: `app.py`

### 5. Troubleshooting

#### If deployment fails with dependency errors:

1. Check the build logs in Streamlit Cloud
2. Ensure `requirements.txt` has compatible versions
3. Try pinning specific versions if needed

#### Common Issues:

**PyArrow Error:**
- Ensure `pyarrow>=14.0.0` is in requirements.txt

**GeoPandas/Shapely Error:**
- The `packages.txt` file handles system dependencies
- Ensure it includes: gdal-bin, libgdal-dev, libspatialindex-dev

**GEE Authentication Error:**
- Verify secrets are correctly configured in Streamlit Cloud
- Check that the service account has Earth Engine API enabled

**Memory Issues:**
- Streamlit Cloud free tier has limited resources
- Consider optimizing data loading and caching

### 6. Post-Deployment

Once deployed:
1. Your app will be available at: `https://[app-name].streamlit.app`
2. Any push to the main branch will trigger automatic redeployment
3. Monitor app health in the Streamlit Cloud dashboard

### 7. Custom Domain (Optional)

To use a custom domain:
1. Go to Settings → General
2. Add your custom domain
3. Configure DNS records as instructed

## Files Required for Deployment

- ✅ `app.py` - Main application
- ✅ `requirements.txt` - Python dependencies
- ✅ `packages.txt` - System dependencies
- ✅ `.gitignore` - Excludes secrets from Git
- ✅ `pages/` - Multi-page app structure
- ✅ `modules/` - Helper modules
- ✅ `config/` - Configuration files
- ⚠️ `.streamlit/secrets.toml` - **DO NOT COMMIT** (add via Cloud UI)

## Security Best Practices

1. ✅ Never commit secrets to Git
2. ✅ Use Streamlit Cloud's secrets management
3. ✅ Keep `.streamlit/secrets.toml` in `.gitignore`
4. ✅ Rotate service account keys periodically
5. ✅ Limit service account permissions to minimum required

## Monitoring

Monitor your app:
- View logs in Streamlit Cloud dashboard
- Check resource usage
- Monitor error rates
- Track deployment history

## Support

- Streamlit Docs: https://docs.streamlit.io/streamlit-community-cloud
- GEE Docs: https://developers.google.com/earth-engine
- Issues: https://github.com/El-Naggar8876/ABCDryBASIN-Knowledge-Portal/issues
