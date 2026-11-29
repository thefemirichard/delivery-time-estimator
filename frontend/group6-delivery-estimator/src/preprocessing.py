"""Step 2 - Clean the data (Preprocessing member).

One place that defines the cleaning rules and the scikit-learn preprocessor, so
training (src/train_model.py) and the app (src/prediction.py) prepare a delivery
in exactly the same way.
"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder, StandardScaler

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "dataset" / "data.csv"

# ---- Scope decision (Scoping member should confirm) -------------------------
# The estimate is asked for when the order is placed, so we may only use facts
# known at that moment.
#   * ride_time_min is FORBIDDEN: total time = ride time + prep time, so it
#     would leak the answer (guide, section 6, point 2).
#   * restaurant_prep_min is only known after the restaurant finishes. It is
#     left out by default. Set to True only if the group decides the estimate
#     is made once the restaurant has confirmed a prep time.
USE_PREP_TIME = False

TARGET = "total_delivery_time_min"
NUMERIC = ["distance_km"] + (["restaurant_prep_min"] if USE_PREP_TIME else [])
ORDINAL = ["traffic"]                       # has a natural order
TRAFFIC_ORDER = ["Light", "Moderate", "Heavy"]
NOMINAL = ["time_of_day", "vehicle", "pickup_area", "dropoff_area"]  # no order
FEATURES = NUMERIC + ORDINAL + NOMINAL

TEXT_COLUMNS = ["pickup_area", "dropoff_area", "time_of_day", "traffic", "vehicle"]
NUMBER_COLUMNS = ["distance_km", "ride_time_min", "restaurant_prep_min", TARGET]


def load_data(path=DATA_PATH) -> pd.DataFrame:
    return pd.read_csv(path)


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Fix text/number problems and remove impossible rows."""
    df = df.copy()
    for col in TEXT_COLUMNS:                      # extra spaces, "NaN" as text
        df[col] = df[col].astype("string").str.strip()
        df[col] = df[col].replace({"NaN": pd.NA, "nan": pd.NA, "": pd.NA})
    for col in NUMBER_COLUMNS:                    # numbers stored as text
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.drop_duplicates(subset="order_id") if "order_id" in df else df.drop_duplicates()
    df = df.dropna(subset=FEATURES + [TARGET])    # drop rows with missing values
    df = df[(df["distance_km"] > 0) & (df[TARGET] > 0)]   # impossible rows
    df = df[df["traffic"].isin(TRAFFIC_ORDER)]
    for col in TEXT_COLUMNS:                      # plain str so sklearn is happy
        df[col] = df[col].astype(str)
    return df.reset_index(drop=True)


def split_xy(df: pd.DataFrame):
    return df[FEATURES], df[TARGET]


def build_preprocessor() -> ColumnTransformer:
    """Scale numbers, order traffic, one-hot the rest. Unseen values are
    tolerated so the app never crashes on a new area or vehicle."""
    return ColumnTransformer([
        ("num", StandardScaler(), NUMERIC),
        ("ord", OrdinalEncoder(categories=[TRAFFIC_ORDER],
                               handle_unknown="use_encoded_value",
                               unknown_value=-1), ORDINAL),
        ("cat", OneHotEncoder(handle_unknown="ignore"), NOMINAL),
    ])
