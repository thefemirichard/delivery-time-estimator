"""Train the model and save it to models/model.pkl. Owner: Main Developer.

Run from the repo root:  python src/train_model.py
"""
import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

from preprocessing import TARGET, build_preprocessor, clean_data, load_raw_data

MODEL_PATH = "models/model.pkl"


def main() -> None:
    df = clean_data(load_raw_data())

    X = df.drop(columns=[TARGET])   # features: everything except the answer
    y = df[TARGET]                  # target: minutes taken

    # Hold back 20% of deliveries for testing; random_state makes it repeatable
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Preprocessing + model in ONE pipeline, so the app prepares data identically.
    # TODO: swap the algorithm after the Algorithm Selection member's comparison.
    model = Pipeline(
        steps=[
            ("preprocessor", build_preprocessor()),
            ("model", RandomForestRegressor(random_state=42)),
        ]
    )
    model.fit(X_train, y_train)

    print("Test R2:", model.score(X_test, y_test))
    joblib.dump(model, MODEL_PATH)
    print("Saved", MODEL_PATH)


if __name__ == "__main__":
    main()
