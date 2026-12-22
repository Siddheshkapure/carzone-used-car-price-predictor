# 🚗 Car Zone: Used Car Price Predictor

Estimate the listing price of a used car in India.

**[Open the live app](https://carzone-used-car-price-predictor-qf6zrpjxzgqfhokga2yvmi.streamlit.app/)**

The first price estimate can take about a minute while the server wakes up.

## Features
- Price estimate by brand, model, variant, year, kilometres, fuel, transmission, city and owner count
- Car search by budget and fuel type
- Loan EMI calculator
- User accounts with saved cars

## Tech stack
| Part | Tool |
|---|---|
| Website | Streamlit |
| API | FastAPI, hosted on Render |
| Model | scikit-learn Gradient Boosting |
| Database and login | Supabase |
| Automated tests | pytest, GitHub Actions |

## Model performance
The data has 40,320 used car listings from CarDekho, Cars24 and Spinny (2025 to 2026).

| Model | R² | Average error | Median error |
|---|---|---|---|
| Ridge | 0.74 | ₹1.73 lakh | 15.9% |
| **Gradient Boosting** | **0.81** | **₹1.21 lakh** | **10.5%** |

## Run locally
Use Python 3.12.

```bash
pip install -r requirements.txt
uvicorn api:app          # terminal 1
streamlit run app.py     # terminal 2
```

Login and saved cars need `SUPABASE_URL` and `SUPABASE_KEY`, and the table in `database.sql`.

```bash
python train.py            # retrain the model
python -m pytest tests     # run tests
```

## Limitations
Estimates are based on asking prices, not final sale prices. Car condition, accident history and service records are not considered.
