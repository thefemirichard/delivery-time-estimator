# NOTE: placeholder inputs follow the Kaggle (India) columns. Replace them with the Nigerian fields in dataset/source.md once the group agrees the final input list.
"""Streamlit app. Owner: Main Developer.

Run from the repo root:  streamlit run frontend/app.py
"""
import os
import sys

import streamlit as st

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from prediction import predict_delivery_time  # noqa: E402

st.title("Delivery Time Estimator")
st.write("Enter the delivery details to get an estimated time in minutes.")

# TODO: make these inputs match the feature columns used in training.
distance = st.number_input("Distance (km)", min_value=0.0, value=5.0)
traffic = st.selectbox("Traffic", ["low", "medium", "high", "jam"])
weather = st.selectbox("Weather", ["sunny", "cloudy", "windy", "fog", "stormy", "sandstorms"])
vehicle = st.selectbox("Vehicle", ["motorcycle", "scooter", "electric_scooter", "bicycle"])
extra = st.selectbox("Other deliveries on the same trip", [0, 1, 2, 3])

if st.button("Estimate"):
    inputs = {
        "distance": distance,
        "traffic": traffic,
        "weather": weather,
        "type_of_vehicle": vehicle,
        "multiple_deliveries": extra,
    }
    try:
        minutes = predict_delivery_time(inputs)
        st.success(f"Estimated delivery time: about {minutes:.0f} minutes")
        st.caption("This is an estimate, not a guarantee.")
    except FileNotFoundError:
        st.error("No trained model found. Run src/train_model.py first.")
