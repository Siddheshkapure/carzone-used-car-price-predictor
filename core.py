import pandas as pd

FEATURES = ["Brand", "Model", "Variant_Key", "Fuel_Type", "Transmission", "City",
            "age", "Kms_Driven", "Owner"]


def load_cars(path="data/cars.csv"):
    df = pd.read_csv(path)
    df["age"] = df.Listing_Year - df.Year
    return df


def emi(principal, annual_rate, months):
    r = annual_rate / 1200
    if r == 0:
        return principal / months
    return principal * r * (1 + r) ** months / ((1 + r) ** months - 1)
