"""Steps 3-7 - Split, compare algorithms, train, test and save the model.

Run from the project folder:   python src/train_model.py
"""
import json
import sys
from pathlib import Path

import joblib
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import KFold, cross_val_score, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.tree import DecisionTreeRegressor

sys.path.insert(0, str(Path(__file__).resolve().parent))
import preprocessing as pp  # noqa: E402

ROOT = pp.ROOT
MODEL_PATH = ROOT / "models" / "model.pkl"
META_PATH = ROOT / "models" / "metadata.json"
DOCS = ROOT / "documentation"


def rmse(y, p):
    return float(np.sqrt(mean_squared_error(y, p)))


def main():
    df = pp.clean_data(pp.load_data())
    X, y = pp.split_xy(df)

    # Step 3: hold back 20% the model never sees while learning
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42)

    # Step 4: shortlist (same three as the guide, one pipeline each)
    candidates = {
        "Linear Regression": LinearRegression(),
        "Decision Tree": DecisionTreeRegressor(random_state=42),
        "Random Forest": RandomForestRegressor(n_estimators=200, random_state=42),
    }
    cv = KFold(n_splits=5, shuffle=True, random_state=42)  # small data -> cross-validate

    results, fitted = {}, {}
    for name, estimator in candidates.items():
        pipe = Pipeline([("prep", pp.build_preprocessor()), ("model", estimator)])
        cv_mae = -cross_val_score(pipe, X_train, y_train, cv=cv,
                                  scoring="neg_mean_absolute_error").mean()
        pipe.fit(X_train, y_train)                             # Step 5: train
        tr, te = pipe.predict(X_train), pipe.predict(X_test)   # Step 6: test
        results[name] = {
            "cv_mae": round(float(cv_mae), 2),
            "train_mae": round(float(mean_absolute_error(y_train, tr)), 2),
            "test_mae": round(float(mean_absolute_error(y_test, te)), 2),
            "test_rmse": round(rmse(y_test, te), 2),
            "test_r2": round(float(r2_score(y_test, te)), 3),
            "train_r2": round(float(r2_score(y_train, tr)), 3),
        }
        fitted[name] = pipe
        print(f"{name:18s} {results[name]}")

    # Choose by cross-validated MAE on the training data (not the test set)
    best = min(results, key=lambda n: results[n]["cv_mae"])
    model = fitted[best]
    abs_err = np.abs(y_test.to_numpy() - model.predict(X_test))
    band = round(float(np.quantile(abs_err, 0.8)), 1)    # 80% of test misses are smaller

    # Step 7: save the model and what the app needs to build its form
    MODEL_PATH.parent.mkdir(exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    routes = (df.groupby(["pickup_area", "dropoff_area"]).distance_km
                .agg(["mean", "count"]).reset_index())
    meta = {
        "best_model": best,
        "use_prep_time": pp.USE_PREP_TIME,
        "features": pp.FEATURES,
        "pickup_areas": sorted(df.pickup_area.unique().tolist()),
        "dropoff_areas": sorted(df.dropoff_area.unique().tolist()),
        "vehicles": sorted(df.vehicle.unique().tolist()),
        "time_of_day_traffic": df.groupby("time_of_day").traffic.first().to_dict(),
        "routes": {f"{r['pickup_area']}|{r['dropoff_area']}":
                   {"km": round(float(r["mean"]), 1), "orders": int(r["count"])}
                   for _, r in routes.iterrows()},
        "distance_range_km": [float(df.distance_km.min()), float(df.distance_km.max())],
        "prep_default_min": int(round(df.restaurant_prep_min.mean())),
        "error_band_min": band,
        "n_rows": int(len(df)), "n_train": int(len(X_train)), "n_test": int(len(X_test)),
        "results": results,
    }
    META_PATH.write_text(json.dumps(meta, indent=2))
    write_docs(meta)
    print(f"\nBest by cross-validated MAE: {best}. Saved {MODEL_PATH.name}.")


def write_docs(meta):
    DOCS.mkdir(exist_ok=True)
    r, best = meta["results"], meta["best_model"]
    rows = "\n".join(
        f"| {n} | {v['cv_mae']} | {v['train_mae']} | {v['test_mae']} | {v['test_rmse']} | {v['test_r2']} |"
        for n, v in r.items())
    table = ("| Algorithm | CV MAE (train, 5-fold) | Train MAE | Test MAE | Test RMSE | Test R2 |\n"
             "|---|---|---|---|---|---|\n" + rows)
    b = r[best]
    gap = round(b["test_mae"] - b["train_mae"], 2)
    (DOCS / "algorithm_selection.md").write_text(f"""# Algorithm selection

Data: Lagos food-delivery file in `dataset/data.csv` ({meta['n_rows']} rows; see `dataset/source.md`).
Split: {meta['n_train']} training / {meta['n_test']} test rows, `random_state=42`.

{table}

**Rule used:** pick the lowest cross-validated MAE on the training data, so the
test set plays no part in the choice. With only a few hundred rows one split can
mislead, which is why 5-fold cross-validation is used.

**Chosen: {best}.** Linear Regression is the baseline; a straight line cannot
easily capture that the cost of each extra kilometre depends on traffic and vehicle.
A single Decision Tree tends to memorise; compare its train and test MAE above.
All numbers come from this small dataset and should be re-run when more data arrives.
""")
    (DOCS / "testing_results.md").write_text(f"""# Testing results

Model: **{best}** (scored on {meta['n_test']} held-out deliveries it never saw while learning).

| Metric | Value |
|---|---|
| MAE (lead metric) | {b['test_mae']} min |
| RMSE | {b['test_rmse']} min |
| R2 | {b['test_r2']} |
| Train MAE | {b['train_mae']} min |
| Test minus train MAE | {gap} min |

80% of test estimates were within {meta['error_band_min']} min of the real time.
The app shows this as its "typical range".

## Limits to state in the report
- Small sample ({meta['n_rows']} rows): scores can move a lot with a different split.
- Prep time is {'used as an input' if meta['use_prep_time'] else 'not used (it is not known when the order is placed)'}.
- Rare areas have few rows; unseen areas are ignored by the encoder rather than crashing.
- Traffic is fully determined by time of day in this file, so the model cannot
  separate the two effects.
- Present every prediction as an estimate and say which data it came from.
""")


if __name__ == "__main__":
    main()
