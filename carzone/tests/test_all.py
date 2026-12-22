from fastapi.testclient import TestClient
from streamlit.testing.v1 import AppTest
from api import app
from core import emi

CAR = dict(Brand="Maruti Suzuki", Model="Swift", Variant_Key="vxi", Fuel_Type="Petrol",
           Transmission="Manual", City="Delhi", age=5, Kms_Driven=40000, Owner=0)


def test_emi():
    assert round(emi(500000, 10, 36)) == 16134


def test_api():
    client = TestClient(app)
    assert client.post("/predict", json=CAR).json()["price_lakh"] > 0
    assert client.post("/predict", json={**CAR, "Kms_Driven": -1}).status_code == 422


def test_pages_load():
    at = AppTest.from_file("../app.py", default_timeout=60).run()
    for page in at.sidebar.radio[0].options:
        at.sidebar.radio[0].set_value(page).run()
        assert not at.exception
