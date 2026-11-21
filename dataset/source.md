# Dataset source

Owner: Dataset Collection member

| Field | Value |
| --- | --- |
| Name | Food Delivery Dataset |
| Link | https://www.kaggle.com/datasets/gauravmalik26/food-delivery-dataset |
| Original publisher | HackerEarth machine learning competition (per published write-ups) |
| Date downloaded | |
| Licence | (check on the Kaggle page) |
| Rows / columns | about 45,593 rows, 20 columns (confirm against the file) |
| File in this repo | `dataset/data.csv` |

## Columns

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

## Limitations

- Data is from Indian cities, so results may not match conditions elsewhere.
- No order-size column and no ready-made distance column; distance is calculated from the coordinates.
- Missing values may be written as the text "NaN".
- Bicycles, Semi-Urban cities and festival days have very few rows.
- Add anything else you find.
