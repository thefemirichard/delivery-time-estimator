# Delivery Time Estimator

**Live app:** https://delivery-time-estimator.streamlit.app/

Group 6 machine learning project (BU-COS325). A regression model that estimates how many minutes a delivery will take in a Nigerian city, plus a small Streamlit app to try it.

Data: the real project data is Nigerian data collected by the group (`dataset/data.csv`). The Kaggle Food Delivery Dataset (India) is a reference only, used to build the pipeline and compare. See `dataset/source.md`.

## Folder structure

| Folder / file | What goes here |
| --- | --- |
| `dataset/` | `data.csv` (Nigerian data), `kaggle_reference.csv` (India, reference only), `source.md` (data plan, sources, column meanings, limits) |
| `notebooks/` | `data_cleaning.ipynb`, `model_evaluation.ipynb` |
| `src/` | `preprocessing.py`, `train_model.py`, `prediction.py` |
| `models/` | `model.pkl`, the saved trained model |
| `frontend/` | `app.py`, the Streamlit app |
| `documentation/` | requirements, scope, algorithm comparison, test results, review checklist, final report |
| `presentation/` | slides and speaker notes |

## Setup

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
python src/train_model.py          # trains and saves models/model.pkl
streamlit run frontend/app.py      # opens the app
```

## Team roles

| Role | Member |
| --- | --- |
| Scoping & Requirements | |
| Dataset Collection | |
| Data Preprocessing | |
| Algorithm Selection | |
| Main Developer (ML + UI) | |
| Code Assembler | |
| Model Testing & Evaluation | |
| Review & Completion Checker | |
| Documentation & Report Writing | |
| Presenter | |

## Working rules

- One shared repository. Upload to the folder that matches your role.
- Use clear commit messages, for example "Add functional requirements".
- For code changes, use a branch and a pull request so the Code Assembler can review before merging.
- Do not edit the same file as someone else without agreeing first.
- Never upload passwords, API keys or private information.
