import joblib
import numpy as np
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel, Field
from core import FEATURES

app = FastAPI(title="Car Zone API")
model = joblib.load("model.joblib")


class Car(BaseModel):
    Brand: str
    Model: str
    Variant_Key: str
    Fuel_Type: str
    Transmission: str
    City: str
    age: int = Field(ge=0, le=40)
    Kms_Driven: int = Field(ge=0, le=500_000)
    Owner: int = Field(ge=0, le=3)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict")
def predict(car: Car):
    row = pd.DataFrame([car.model_dump()])[FEATURES]
    return {"price_lakh": round(float(np.exp(model.predict(row)[0])), 2)}
