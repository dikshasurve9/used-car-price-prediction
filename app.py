
import streamlit as st
import numpy as np
import pandas as pd
import joblib

# Load saved model and columns
model = joblib.load("model.pkl")
columns = joblib.load("columns.pkl")

st.title("🚗 Used Car Price Prediction")
st.caption("India Used Car Price Prediction Project")
st.write("Enter your car details below to estimate its selling price.")
st.write("Predict the selling price of your used car")

# User inputs
year = st.number_input("Manufacturing Year", 2000, 2026, 2018)
present_price = st.number_input("Present Price (Lakhs)", min_value=0.1, value=5.0)
kms_driven = st.number_input("Kilometres Driven", min_value=0, value=30000)
owner = st.selectbox("Number of Previous Owners", [0, 1, 2, 3])

fuel = st.selectbox("Fuel Type", ["Petrol", "Diesel"])
seller = st.selectbox("Seller Type", ["Dealer", "Individual"])
transmission = st.selectbox("Transmission", ["Manual", "Automatic"])

brand = st.selectbox(
    "Car Brand",
    ["alto", "amaze", "baleno", "brio", "camry", "city",
     "creta", "dzire", "ertiga", "fortuner", "i10", "i20",
     "innova", "jazz", "swift", "verna", "wagon"]
)

if st.button("Predict Selling Price"):

    
    car_age = 2026 - year
    input_data = pd.DataFrame(0, index=[0], columns=columns)
    input_data["Year"] = year
    input_data["Present_Price"] = present_price
    input_data["Kms_Driven"] = kms_driven
    input_data["Owner"] = owner
    input_data["Car_Age"] = car_age

    if fuel == "Diesel":
        input_data["Fuel_Type_Diesel"] = 1
    else:
        input_data["Fuel_Type_Petrol"] = 1

    if seller == "Individual":
        input_data["Seller_Type_Individual"] = 1

    if transmission == "Manual":
        input_data["Transmission_Manual"] = 1

    brand_column = "Brand_" + brand
    if brand_column in columns:
        input_data[brand_column] = 1

    prediction = model.predict(input_data)
    selling_price = np.exp(prediction[0])

    st.success(f"Estimated Selling Price: ₹{selling_price:.2f} Lakhs")

    st.subheader("Car Details")
    st.write("Manufacturing Year:", year)
    st.write("Present Price:", present_price, "Lakhs")
    st.write("Kilometres Driven:", kms_driven)
    st.write("Car Brand:", brand)
    st.write("Previous Owners:", owner)
    st.write("Fuel Type:", fuel)
    st.write("Seller Type:", seller)
    st.write("Transmission:", transmission)

    st.info("Note: This is an estimated selling price.")
