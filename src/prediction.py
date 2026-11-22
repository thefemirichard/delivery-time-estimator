"""Load the saved model and predict delivery time. Owner: Main Developer."""
import joblib
import pandas as pd

MODEL_PATH = "models/model.pkl"


def load_model(path: str = MODEL_PATH):
    return joblib.load(path)


def predict_delivery_time(inputs: dict, model=None) -> float:
    """Return the estimated minutes for one delivery.

    `inputs` maps feature names to values, e.g.
    {"distance_km": 5.0, "traffic": "high", "weather": "clear", ...}
    The keys must match the feature columns used in train_model.py.
    """
    model = model or load_model()
    row = pd.DataFrame([inputs])
    return float(model.predict(row)[0])
