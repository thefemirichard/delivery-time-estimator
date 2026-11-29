"""Use the saved model. The app calls predict_minutes(); nothing is re-trained."""
import json
from pathlib import Path

import joblib
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = ROOT / "models" / "model.pkl"
META_PATH = ROOT / "models" / "metadata.json"


def load_model():
    """Return (pipeline, metadata). Run src/train_model.py first."""
    if not MODEL_PATH.exists():
        raise FileNotFoundError("models/model.pkl not found - run: python src/train_model.py")
    return joblib.load(MODEL_PATH), json.loads(META_PATH.read_text())


def predict_minutes(model, meta, distance_km, time_of_day, vehicle,
                    pickup_area, dropoff_area, restaurant_prep_min=None):
    """Estimate total delivery minutes. Returns dict with minutes, low, high, traffic."""
    traffic = meta["time_of_day_traffic"].get(time_of_day, "Moderate")
    row = {
        "distance_km": float(distance_km),
        "traffic": traffic,
        "time_of_day": time_of_day,
        "vehicle": vehicle,
        "pickup_area": pickup_area,
        "dropoff_area": dropoff_area,
    }
    if meta["use_prep_time"]:
        row["restaurant_prep_min"] = float(
            restaurant_prep_min if restaurant_prep_min is not None else meta["prep_default_min"])
    X = pd.DataFrame([row])[meta["features"]]
    minutes = float(model.predict(X)[0])
    band = meta["error_band_min"]
    return {"minutes": minutes, "low": max(minutes - band, 1.0),
            "high": minutes + band, "traffic": traffic}
