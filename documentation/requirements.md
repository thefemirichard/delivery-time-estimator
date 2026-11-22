# Requirements

Owner: Scoping & Requirements (Femi). Status: final, ready for the group.

## Target users

- **Customers** ordering food or parcels in Lagos (main user).
- **Restaurants and dispatchers** who want to set honest delivery times (secondary).

## Functional requirements (what the system must do)

| ID | Requirement |
| --- | --- |
| F1 | Accept the nine delivery inputs listed in `documentation/system_scope.md` (distance, zone, traffic, weather, order hour, day type, vehicle, address type, order size, extra drops). |
| F2 | Return one estimated delivery time in whole minutes. |
| F3 | Show a short note that the number is an estimate, not a guarantee. |
| F4 | Reject or correct impossible inputs (negative distance, hour outside 0 to 23). |
| F5 | Use the same data preparation for a new delivery as was used in training (one sklearn Pipeline). |
| F6 | Load the saved model from `models/model.pkl`; if it is missing, show a clear message instead of crashing. |
| F7 | Be retrainable by running `python src/train_model.py`. |

## Non-functional requirements

| Area | Requirement |
| --- | --- |
| Usability | A user gets an estimate in under a minute, using dropdowns and one number box, with no technical terms. |
| Reliability | No crash on a value the model has not seen (for example a rare vehicle type). |
| Response time | Estimate shown within 3 seconds on a normal laptop. |
| Accuracy | Judged on held-out data with MAE, RMSE and R2. Target: beat a simple baseline (predicting the average time). No fixed number is promised because the data is small. |
| Security and privacy | No names, phone numbers or home addresses in the data or the app. No passwords or keys in the repo. |
| Hardware and software | Python 3, scikit-learn, pandas, Streamlit, a normal laptop, no internet needed to run. |
| Maintainability | Code split into `src/preprocessing.py`, `src/train_model.py`, `src/prediction.py`; every folder has an owner. |

## Acceptance checklist (used by the Review & Completion Checker)

- [ ] The app runs with `streamlit run frontend/app.py` from a clean copy.
- [ ] Every input in F1 is in the app, and the names match the training columns.
- [ ] The report states the data source, the size of the dataset and that results are for Lagos only.
- [ ] Test scores come from data the model never trained on.
