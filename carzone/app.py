import os
import requests
import streamlit as st
from core import emi, load_cars

st.set_page_config(page_title="Car Zone", page_icon="🚗", layout="wide")


def setting(key, default=""):
    try:
        return st.secrets[key]
    except (KeyError, FileNotFoundError):
        return os.getenv(key, default)


@st.cache_data
def get_data():
    return load_cars()


def database():
    """One Supabase client per browser session, so logins are never shared."""
    if "db" not in st.session_state:
        from supabase import create_client
        st.session_state.db = create_client(setting("SUPABASE_URL"), setting("SUPABASE_KEY"))
    return st.session_state.db


cars = get_data()
st.sidebar.image("assets/logo.png", width=150)
page = st.sidebar.radio("Menu", ["Price estimate", "Find cars", "EMI calculator", "Saved cars"])
st.title(page)

if page == "Price estimate":
    a, b, c = st.columns(3)
    brand = a.selectbox("Brand", sorted(cars.Brand.unique()))
    name = b.selectbox("Model", sorted(cars[cars.Brand == brand].Model.unique()))
    match = cars[(cars.Brand == brand) & (cars.Model == name)]
    variant = c.selectbox("Variant", sorted(match.Variant_Key.unique()))
    fuel = a.selectbox("Fuel", sorted(match.Fuel_Type.unique()))
    gear = b.selectbox("Transmission", sorted(match.Transmission.unique()))
    city = c.selectbox("City", sorted(cars.City.unique()))
    year = a.number_input("Year", int(match.Year.min()), 2026, int(match.Year.median()))
    km = b.number_input("Kilometres driven", 0, 500_000, 40_000, 5_000)
    owner = c.number_input("Owner count, as recorded in the data", 0, 3, 0)
    if st.button("Estimate price", type="primary"):
        car = dict(Brand=brand, Model=name, Variant_Key=variant, Fuel_Type=fuel,
                   Transmission=gear, City=city, age=2026 - year, Kms_Driven=km, Owner=owner)
        try:
            r = requests.post(setting("API_URL", "http://localhost:8000") + "/predict",
                              json=car, timeout=90)
            r.raise_for_status()
            st.metric("Estimated listing price", f"₹{r.json()['price_lakh']:.2f} lakh")
        except requests.RequestException:
            st.error("The price service did not respond. Wait a minute and try again.")

elif page == "Find cars":
    budget = st.number_input("Maximum budget (₹ lakh)", 0.5, 500.0, 5.0, 0.5)
    fuel = st.multiselect("Fuel", sorted(cars.Fuel_Type.unique()))
    found = cars[cars.Selling_Price <= budget]
    if fuel:
        found = found[found.Fuel_Type.isin(fuel)]
    found = found.sort_values(["Year", "Kms_Driven"], ascending=[False, True])
    st.caption(f"{len(found):,} listings. Showing up to 500, newest first.")
    st.dataframe(found[["Brand", "Model", "Variant", "Year", "Kms_Driven", "Fuel_Type",
                        "City", "Selling_Price"]].head(500), hide_index=True)

elif page == "EMI calculator":
    loan = st.number_input("Loan amount (₹ lakh)", 0.5, 500.0, 4.0, 0.5)
    months = st.slider("Months", 12, 84, 36, 6)
    rate = st.slider("Annual interest rate (%)", 0.0, 20.0, 10.0, 0.25)
    st.metric("Monthly EMI", f"₹{emi(loan * 100_000, rate, months):,.0f}")

elif not setting("SUPABASE_URL"):
    st.info("Add SUPABASE_URL and SUPABASE_KEY to switch on login and saved cars.")

elif "user" not in st.session_state:
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    a, b = st.columns(2)
    log_in, sign_up = a.button("Log in"), b.button("Create account")
    if log_in or sign_up:
        auth = database().auth
        action = auth.sign_in_with_password if log_in else auth.sign_up
        try:
            res = action({"email": email, "password": password})
        except Exception as error:
            st.error(str(error))
        else:
            if res.session:
                st.session_state.user = res.user.email
                st.rerun()
            st.success("Check your email to confirm the account, then log in.")

else:
    table = database().table("saved_cars")
    pick = st.selectbox("Car", sorted((cars.Brand + " " + cars.Model).unique()))
    if st.button("Save car"):
        table.insert({"car": pick}).execute()
    for row in database().table("saved_cars").select("*").execute().data:
        a, b = st.columns([4, 1])
        a.write(row["car"])
        if b.button("Remove", key=row["id"]):
            database().table("saved_cars").delete().eq("id", row["id"]).execute()
            st.rerun()
    if st.button("Log out"):
        database().auth.sign_out()
        del st.session_state.user
        st.rerun()
