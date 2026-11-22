# Dataset source

Owner: Dataset Collection member

## Data plan: Nigeria first

This project is about delivery in Nigeria. We found no public per-delivery dataset from Nigeria, so we use two datasets:

| Dataset | Role | File |
| --- | --- | --- |
| **Nigerian data** (collected by the group) | The real project data. Final model, scores and report use this. | `dataset/data.csv` |
| **Kaggle Food Delivery Dataset** (India) | Reference only. Used to build and test the pipeline while Nigerian data is collected, and to compare. Never reported as Nigerian results. | `dataset/kaggle_reference.csv` |

Steps:
1. Build and test `src/preprocessing.py` and `src/train_model.py` on the Kaggle file.
2. Collect Nigerian deliveries (see below) and save them as `dataset/data.csv`.
3. Retrain on the Nigerian data and report those scores.
4. Ask the lecturer to approve collected data (or the Kaggle file) as the project dataset.

Open decisions (record the answer here once the group agrees):
- City or cities covered: 
- Definition of "time taken" (order placed to delivered? pickup to delivered?): 
- Target number of rows: 

## Nigerian data: fields to collect

| Field | Notes |
| --- | --- |
| City / area | e.g. Lagos Island, Mainland, Abuja Garki |
| Distance (km) | Pickup to drop-off, from a maps app |
| Go-slow traffic | Low / Medium / High / Standstill |
| Weather | Clear, rain, harmattan haze, etc. |
| Time of day | Hour the order was placed |
| Day type | Weekday, weekend, public holiday |
| Rider's vehicle | Bike, keke, car, bicycle |
| Address type | Exact address or landmark-based |
| Order size | Small, medium, large |
| Extra drops | Other deliveries on the same trip |
| **Time taken (min)** | **Target.** One definition, used by everyone. |

Ways to collect: group log of own orders, vendor or rider records (with permission), short survey, or clearly labelled simulated rows (say so in the report).

Data rules:
- No names, phone numbers or home addresses.
- Get permission before using anyone's records.
- Everyone uses the same clock and the same definition of time taken.
- Expect small data (hundreds of rows), so use cross-validation.

| Field | Value (Nigerian data) |
| --- | --- |
| Collection method | |
| Date collected | |
| Rows / columns | |
| Permission / approval | |

## Kaggle reference dataset (India)

| Field | Value |
| --- | --- |
| Name | Food Delivery Dataset |
| Link | https://www.kaggle.com/datasets/gauravmalik26/food-delivery-dataset |
| Original publisher | HackerEarth machine learning competition (per published write-ups) |
| Date downloaded | |
| Licence | (check on the Kaggle page) |
| Rows / columns | about 45,593 rows, 20 columns (confirm against the file) |
| File in this repo | `dataset/kaggle_reference.csv` |

### Columns

Confirm each column against the real file and fix this table.

| Column | Meaning |
| --- | --- |
| ID | Unique order number |
| Delivery_person_ID | Rider ID (starts with a city code) |
| Delivery_person_Age | Rider's age |
| Delivery_person_Ratings | Rider's average rating |
| Restaurant_latitude, Restaurant_longitude | Where the food starts |
| Delivery_location_latitude, Delivery_location_longitude | Where the food goes |
| Order_Date | Date of the order |
| Time_Orderd | Time the order was placed |
| Time_Order_picked | Time the rider collected the food |
| Weatherconditions | Fog, Stormy, Cloudy, Sandstorms, Windy, Sunny |
| Road_traffic_density | Low, Medium, High, Jam |
| Vehicle_condition | 0 (best) to 3 (worst) |
| Type_of_order | Snack, Meal, Drinks, Buffet |
| Type_of_vehicle | Bicycle, scooter, motorcycle, electric scooter |
| multiple_deliveries | Extra deliveries on the same trip (0 to 3) |
| Festival | Yes or No |
| City | Urban, Semi-Urban, Metropolitian |
| Time_taken(min) | **Target**: minutes the delivery took |

### Limitations

- Data is from Indian cities, so results do not describe Nigerian conditions.
- No order-size column and no ready-made distance column; distance is calculated from the coordinates.
- Missing values may be written as the text "NaN".
- Bicycles, Semi-Urban cities and festival days have very few rows.
- Messy rows exist (rider aged 15, 6-star ratings, bad coordinates).
- Add anything else you find.
