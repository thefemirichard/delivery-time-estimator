# Dataset source

Owner: Dataset Collection. Last updated: 29 November 2026 (version 1).

## Summary

The project predicts delivery time in Lagos. Real per-delivery data is not publicly available, so we have two kinds of data and we keep them clearly separate:

| Kind | What it is | Files |
| --- | --- | --- |
| **Real survey data** | Delivery experiences reported by people through our Google Form | `datasetdata.csv` (raw), `processed_dataset.csv` (processed) |
| **Simulated data** | Estimated delivery records modeled on common Lagos routes and on the pattern of our survey. Not real deliveries. | `processed_update_delivery.csv`, and the training file of the deployed app (see below) |

**Version 1 (the deployed app) is trained and tested only on simulated data.** The real survey is a small pilot sample and was not used to train the model. All scores in the report describe how well the model fits the simulated data, not real Lagos deliveries.

## Files in this folder

| File | Rows | What it is |
| --- | --- | --- |
| `datasetdata.csv` | 41 | Raw Google Form export, untouched. Free-text answers, so it is messy. |
| `processed_dataset.csv` | 41 | Survey data after `processing.py`: column names shortened, text converted to numbers. **Impossible values are kept** (see Known issues). |
| `processed_update_delivery.csv` | 260 | Simulated records in the survey's column layout. Its `Timestamp` values (1 Oct to 27 Nov 2026) are generated; the form only opened on 23 Nov. |
| `processing.py` | | Script that turns the raw survey export into `processed_dataset.csv`. Run it from inside `dataset/`. |
| `data_template.csv` | 0 | Blank file with the survey's final column names |

**File the deployed model trained on:** `frontend/group6-delivery-estimator/dataset/data.csv` (260 simulated rows with pickup area, drop-off area, distance, time of day, traffic, vehicle, ride time and preparation time). It has its own notes in `frontend/group6-delivery-estimator/dataset/source.md`.

## Real survey data

| Field | Value |
| --- | --- |
| Collection method | Google Form shared with friends, classmates, family and riders |
| Form link | (https://docs.google.com/forms/d/e/1FAIpQLSfUEe8VzwVDxQ5WJv6WrNM_XCASSfkrtmlNewYscB-DtUbJOg/viewform) |
| Collection period | From 23 November 2026 |
| Responses | 42 (41 in the files above) |
| Definition of time taken | Minutes from the order being placed to it being received |
| City | Lagos (zones: island, mainland, outskirt) |
| Privacy | No names, phone numbers, email addresses or home addresses were asked for. Answers are used only for this class project. |

### Columns (`processed_dataset.csv`)

| Column | Meaning | Values in the form |
| --- | --- | --- |
| `distance_km` | Pickup to drop-off distance, estimated from a maps app | number |
| `zone` | Part of Lagos | island, mainland, outskirt |
| `traffic` | Go-slow on the way | low, medium, high |
| `weather` | Weather | clear, cloudy, rain |
| `order_hour` | Hour the order was placed | 0 to 23 |
| `day_type` | Day of the order | weekday, weekend, public holiday |
| `vehicle` | Rider's vehicle | bike, keke, car, bicycle |
| `address_type` | How the address was given | exact, landmark |
| `order_size` | Size of the order | small, medium, large |
| `extra_drops` | Other deliveries on the same trip (0 to 3; "not sure" counts as 0) | number |
| `time_taken` | **Target:** minutes from order placed to received | number |

### Known issues

- Answers were free text, so many are unusable as typed: distances such as 4000 or 1500, times such as 2 days or 2150 minutes, and answers such as "Very fast".
- `processed_dataset.csv` keeps those rows. Applying a stricter filter (distance 0.5 to 40 km, time 5 to 180 minutes, speed no more than 60 km/h) keeps only 18 of the first 41 rows.
- Almost all rows are bike deliveries on the mainland in clear or cloudy weather, so rain, keke and bicycle are barely represented.
- Times were reported from memory, so some are rounded or imprecise.

## Simulated data

- Built by a team member from researched typical Lagos routes and distances, modeled to resemble the survey data.
- Used for the version 1 model so that the full pipeline (cleaning, comparison, deployment) could be built and tested.
- Never presented as real deliveries. Every report, slide and app caption calls it "simulated".

## Kaggle Food Delivery Dataset (India): reviewed, not used

We looked at the [Kaggle Food Delivery Dataset](https://www.kaggle.com/datasets/gauravmalik26/food-delivery-dataset) as a possible reference. It describes Indian cities, so it does not reflect Lagos roads, traffic or addresses, and it was not used to train or test any model in this project.

## Plan for version 2

1. Collect measured deliveries (vendor or rider records, with permission) and use a stricter form: number-only answers with ranges, a dropdown for address type, and a food-or-parcel question.
2. Record the delivery date so day type and weather can be looked up.
3. Train on real rows and score on real rows only.
