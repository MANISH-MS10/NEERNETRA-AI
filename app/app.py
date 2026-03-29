import streamlit as st
import joblib
import numpy as np

model = joblib.load("model/water_model.pkl")

st.title("💧 NEERNETRA - Water Demand Predictor")

temp = st.slider("Temperature (°C)", 20, 45)
rain = st.slider("Rainfall (mm)", 0, 50)
occupancy = st.slider("Occupancy", 100, 1500)

if st.button("Predict"):
    input_data = np.array([[temp, rain, occupancy]])
    prediction = model.predict(input_data)[0]

    st.success(f"Predicted Water Demand: {int(prediction)} liters")

    if prediction > 2000:
        st.warning("⚠️ High demand - Increase pumping")
    else:
        st.info("✅ Normal demand")