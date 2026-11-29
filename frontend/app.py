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

# Inputs follow the final list in documentation/system_scope.md.
distance_km = st.number_input("Distance (km)", min_value=0.5, max_value=40.0, value=5.0)
zone = st.selectbox("Zone", ["island", "mainland", "outer"])
traffic = st.selectbox("Go-slow (traffic)", ["low", "medium", "high", "standstill"])
weather = st.selectbox("Weather", ["clear", "cloudy", "rain", "haze"])
order_hour = st.slider("Hour the order is placed (0 to 23)", 0, 23, 12)
day_type = st.selectbox("Day type", ["weekday", "weekend", "holiday"])
vehicle = st.selectbox("Rider's vehicle", ["bike", "keke", "car", "bicycle"])
address_type = st.selectbox("Address type", ["exact", "landmark"])
order_size = st.selectbox("Order size", ["small", "medium", "large"])
extra_drops = st.selectbox("Other deliveries on the same trip", [0, 1, 2, 3])

if st.button("Estimate"):
    inputs = {
        "distance_km": distance_km,
        "zone": zone,
        "traffic": traffic,
        "weather": weather,
        "order_hour": order_hour,
        "day_type": day_type,
        "vehicle": vehicle,
        "address_type": address_type,
        "order_size": order_size,
        "extra_drops": extra_drops,
    }
    try:
        minutes = predict_delivery_time(inputs)
        st.success(f"Estimated delivery time: about {minutes:.0f} minutes")
        st.caption("This is an estimate, not a guarantee.")
    except FileNotFoundError:
        st.error("No trained model found. Run src/train_model.py first.")
