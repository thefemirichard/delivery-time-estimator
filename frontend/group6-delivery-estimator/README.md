# Delivery Time Estimator - Group 6 (Lagos)

Regression model that estimates food-delivery minutes from distance, area, time of
day (go-slow level) and vehicle, with a Streamlit app.

## Run it
```
pip install -r requirements.txt
python src/train_model.py        # steps 3-7: split, compare, train, test, save
streamlit run frontend/app.py    # step 8: the app
```
`models/model.pkl` is already included, so the app also runs without re-training.

## Where each step lives
| Step | File | Owner |
|---|---|---|
| 1 Collect data | `dataset/data.csv`, `dataset/source.md` | Dataset |
| 2 Clean data | `src/preprocessing.py` | Preprocessing |
| 3, 5, 7 Split, train, save | `src/train_model.py` -> `models/model.pkl` | Main Developer |
| 4 Pick algorithms | `documentation/algorithm_selection.md` (written by the script) | Algorithm Selection |
| 6 Test | `documentation/testing_results.md` (written by the script) | Testing |
| 8 App | `frontend/app.py`, `src/prediction.py` | Main Developer |

## Decisions to confirm in scope
- The estimate is made when the order is placed, so `ride_time_min` is never used
  (it would leak the answer) and restaurant prep time is off by default
  (`USE_PREP_TIME` in `src/preprocessing.py`).
- The current data may be simulated: read `dataset/source.md` before reporting results.

Not included: the two notebooks (`data_cleaning.ipynb`, `model_evaluation.ipynb`),
`requirements.md`, `problem_statement.md`, `system_scope.md` and the report/slides,
which belong to other roles.
