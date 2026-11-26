
import streamlit as st
import pandas as pd
import joblib

# Load trained model and feature columns
model = joblib.load('car_price_model.pkl')
model_columns = joblib.load('model_columns.pkl')

# Page configuration
st.set_page_config(
    page_title="Used Car Price Prediction",
    page_icon="🚗",
    layout="centered"
)

# Application title
st.title("🚗 Used Car Price Prediction")
st.write("Predict the estimated selling price of your used car.")

st.divider()

# User inputs
st.subheader("Enter Car Details")

km_driven = st.number_input(
    "Kilometers Driven",
    min_value=0,
    max_value=1000000,
    value=50000
)

car_age = st.number_input(
    "Car Age (Years)",
    min_value=0,
    max_value=50,
    value=5
)

fuel = st.selectbox(
    "Fuel Type",
    ["CNG", "Diesel", "Electric", "LPG", "Petrol"]
)

seller_type = st.selectbox(
    "Seller Type",
    ["Dealer", "Individual", "Trustmark Dealer"]
)

transmission = st.selectbox(
    "Transmission",
    ["Automatic", "Manual"]
)

owner = st.selectbox(
    "Owner Type",
    [
        "First Owner",
        "Fourth & Above Owner",
        "Second Owner",
        "Test Drive Car",
        "Third Owner"
    ]
)

brand = st.selectbox(
    "Car Brand",
    [
        "Ambassador", "Audi", "BMW", "Chevrolet", "Daewoo",
        "Datsun", "Fiat", "Force", "Ford", "Honda", "Hyundai",
        "Isuzu", "Jaguar", "Jeep", "Kia", "Land", "MG",
        "Mahindra", "Maruti", "Mercedes-Benz", "Mitsubishi",
        "Nissan", "OpelCorsa", "Renault", "Skoda", "Tata",
        "Toyota", "Volkswagen", "Volvo"
    ]
)

st.divider()

# Prediction button
if st.button("Predict Selling Price"):

    # Create input with all 41 features
    input_data = pd.DataFrame(0, index=[0], columns=model_columns)

    # Add numerical values
    input_data["km_driven"] = km_driven
    input_data["car_age"] = car_age

    # Set categorical values
    for category, value in [
        ("fuel", fuel),
        ("seller_type", seller_type),
        ("transmission", transmission),
        ("owner", owner),
        ("brand", brand)
    ]:
        column_name = f"{category}_{value}"

        if column_name in model_columns:
            input_data[column_name] = 1

    # Predict price
    prediction = model.predict(input_data)[0]

    st.success("Prediction Completed!")

    st.subheader("Estimated Car Selling Price")
    st.markdown(f"## ₹ {prediction:,.2f}")

    st.info("This is an estimated price based on the trained machine learning model.")
