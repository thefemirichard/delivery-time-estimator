# System scope

Owner: Scoping & Requirements (Femi). Status: final, ready for the group. Anything marked DECISION is settled; change it only by agreeing in the group chat.

## In scope

- A regression model for delivery time in Lagos, trained on Nigerian data collected by the group (`dataset/data.csv`). The Kaggle dataset (India) is used only to build the pipeline and compare.
- A Streamlit app that takes delivery details and shows estimated minutes.
- Evaluation with MAE, RMSE and R2 on held-out data, with cross-validation because the data is small.
- Comparison of Linear Regression, Decision Tree and Random Forest.

## Out of scope

- Live traffic or weather feeds
- Real map routing
- Other Nigerian cities
- Deployment to a public server (unless agreed later)

## DECISIONS (settled)

1. **City:** Lagos. Zones: island, mainland, outer (Ikorodu, Epe, Badagry and similar).
2. **Target:** `time_taken` in minutes, from order placed to delivered.
3. **Prediction moment:** before the delivery starts. Every input must be known at order time. Pickup wait, rider rating and actual route are NOT inputs (they are known only later and would leak the answer).
4. **Dataset size:** minimum 100 rows, aim for 150 or more. If the group cannot reach this, clearly labelled simulated rows fill the gap (and the report says so).
5. **Pipeline first:** build and test everything on the Kaggle file, then retrain on the Lagos data.

## Final input list (feature columns)

These exact names are used in `dataset/data.csv`, `src/preprocessing.py`, `src/prediction.py` and `frontend/app.py`.

| Column | Type | Allowed values |
| --- | --- | --- |
| `distance_km` | number | 0.5 to 40 |
| `zone` | category | island, mainland, outer |
| `traffic` | category | low, medium, high, standstill |
| `weather` | category | clear, cloudy, rain, haze |
| `order_hour` | integer | 0 to 23 |
| `day_type` | category | weekday, weekend, holiday |
| `vehicle` | category | bike, keke, car, bicycle |
| `address_type` | category | exact, landmark |
| `order_size` | category | small, medium, large |
| `extra_drops` | integer | 0 to 3 |
| **`time_taken`** | **number (target)** | **5 to 180 minutes** |

Full definitions and a blank CSV with these headers are in `dataset/source.md` and `dataset/data_template.csv`.

## Who can start now (nobody waits for scoping)

| Role | Start here |
| --- | --- |
| Dataset Collection | `documentation/data_collection_form.md` has the form questions and rules. Collect into `dataset/data.csv` using `dataset/data_template.csv`. Target: 100 rows by Wednesday. |
| Data Preprocessing | Build `clean_data` on the Kaggle file using the column mapping in `dataset/source.md`. Output must use the column names above. |
| Algorithm Selection | Compare the three algorithms in `documentation/algorithm_selection.md`. |
| Main Developer | Train in `src/train_model.py` on the cleaned data. The app already uses the final input list. |
| Model Testing | Prepare `notebooks/model_evaluation.ipynb` for MAE, RMSE, R2 and cross-validation. |
| Documentation | Use the problem statement, requirements and this file as the starting content for the report. |
| Review & Completion Checker | Use `documentation/review_checklist.md` and the acceptance list in `requirements.md`. |
