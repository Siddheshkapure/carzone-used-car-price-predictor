# Car Zone
Used car listing price estimator for India: Streamlit, FastAPI, scikit-learn, Supabase.

## Run locally
    pip install -r requirements.txt
    uvicorn api:app          # terminal 1
    streamlit run app.py     # terminal 2
Retrain with `python train.py`. Test with `python -m pytest tests`.

## Deploy
1. Upload this folder to GitHub (use GitHub Desktop so hidden folders are included).
2. Supabase: run `database.sql` in the SQL Editor.
3. Render: New > Blueprint > pick the repository. Copy the service URL.
4. Streamlit Community Cloud: deploy `app.py` with Python 3.12 and add these secrets:

       API_URL = "https://your-service.onrender.com"
       SUPABASE_URL = "https://your-project.supabase.co"
       SUPABASE_KEY = "your publishable (anon) key, never the secret key"

## Data credit
From https://github.com/Suraj4292-c/car-price-app, built from CarDekho, Cars24 and Spinny
listings. Asking prices, shared for education and research. The repository has no licence
file; check the platforms' terms before commercial use.
