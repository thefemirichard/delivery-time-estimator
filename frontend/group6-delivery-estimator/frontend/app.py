import sys
from pathlib import Path
from urllib.parse import urlencode

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from prediction import load_model, predict_minutes  # noqa: E402

st.set_page_config(page_title="Delivery Time Estimator")


@st.cache_resource
def get_model():
    return load_model()


try:
    model, meta = get_model()
except FileNotFoundError as e:
    st.error(str(e))
    st.stop()

st.title("Delivery Time Estimator")
st.caption(f"Lagos delivery estimator · model: {meta['best_model']} · trained on {meta['n_train']} simulated routes")

c1, c2 = st.columns(2)
pickup = c1.selectbox("Pickup area", meta["pickup_areas"])
dropoff = c2.selectbox("Drop-off area", meta["dropoff_areas"])

route = meta["routes"].get(f"{pickup}|{dropoff}")
lo, hi = meta["distance_range_km"]
distance = st.number_input(
    "Distance (km)", min_value=0.5, max_value=100.0,
    value=float(route["km"]) if route else 8.0, step=0.1,
    key=f"dist_{pickup}_{dropoff}")
if route:
    st.caption(f"Known route: average of {route['orders']} past order(s).")
else:
    st.caption("Route not in the data - enter the distance from a maps app.")
maps_url = "https://www.google.com/maps/dir/?" + urlencode({
    "api": 1,
    "origin": f"{pickup}, Lagos, Nigeria",
    "destination": f"{dropoff}, Lagos, Nigeria",
    "travelmode": "driving",
})
st.link_button("View route on Google Maps", maps_url)
if not lo <= distance <= hi:
    st.warning(f"The training data only covers {lo}-{hi} km, so this estimate is less reliable.")

c3, c4 = st.columns(2)
tod = c3.selectbox("Time of day", list(meta["time_of_day_traffic"]))
vehicle = c4.selectbox("Rider's vehicle", meta["vehicles"])
st.write(f"Go-slow (traffic) at this time: **{meta['time_of_day_traffic'][tod]}**")

prep = None
if meta["use_prep_time"]:
    prep = st.slider("Restaurant prep time (min)", 5, 60, meta["prep_default_min"])

if st.button("Estimate delivery time", type="primary"):
    out = predict_minutes(model, meta, distance, tod, vehicle, pickup, dropoff, prep)
    st.metric("Estimated delivery time", f"about {round(out['minutes'])} minutes")
    st.write(f"Typical range: {round(out['low'])}-{round(out['high'])} minutes")
    st.caption("This is an estimate from a small Lagos sample, not a guarantee.")
