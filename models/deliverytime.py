import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_absolute_error, r2_score

np.random.seed(42)

n = 1000

data = pd.DataFrame({
   "Distance_km": np.random.uniform(1, 100, n),
   "Traffic": np.random.uniform(0, 1, n),
   "Weather": np.random.choice(["Sunny", "Rainy", "Cloudy", "Clear"], n),
   "Vehicle_Type": np.random.choice(["Bike", "Car", "Truck", "Keke"], n),
   "Preparation_Time": np.random.uniform(5, 30, n),
   "Time of order": np.random.choice(["Morning", "Afternoon", "Evening", "Night"], n),
   "Time of day": np.random.choice(["Weekday", "Weekend", "Public holiday"], n),
   "size of order": np.random.choice(["Small", "Medium", "Large"], n),
    "Time of delivery": np.random.uniform(10, 120, n),
   "Experience": np.random.choice(["Beginner", "Intermediate", "Expert"], n)
})

traffic_effect = data["Traffic"] * 20

weather_effect = data["Weather"].map({
    "Clear": 0,
    "Rainy": 12,
    "Sunny": 10,
    "Snowy": 20,
    "Cloudy": 5
})

vehicle_effect = data["Vehicle_Type"].map({
    "Bike": 8,
    "Car": 3,
    "Bicycle": 5,
    "Keke": 5,
    "Truck": 15,
    "Walking": 20
})


data["Delivery_Time"] = (
    12
    + data["Distance_km"] * 2.5
    + traffic_effect
    + weather_effect
    + vehicle_effect
    + data["Preparation_Time"] * 0.8
    + np.random.normal(0, 3, n)
)

x = data.drop(columns=["Delivery_Time"])
y = data["Delivery_Time"]

numerical = ["Distance_km", "Traffic", "Preparation_Time", "Time of delivery"]

categorical = [
    "Weather",
    "Vehicle_Type",
    "Time of order",
    "Time of day",
    "size of order",
    "Experience",
]

preprocessor = ColumnTransformer([
    ("categorical", OneHotEncoder(handle_unknown="ignore"), categorical),
    ("numerical", "passthrough", numerical),
])

model = Pipeline([
    ("Preprocessor", preprocessor),
    ("regressor", RandomForestRegressor(n_estimators=150, random_state=42))
])

X_train, X_test, Y_train, Y_test = train_test_split(
    x, y, test_size=0.2, random_state=42
)

model.fit(X_train, Y_train)

predictions = model.predict(X_test)
print("MODEL PERFORMANCE")
print("------------------------")
print("Mean Absolute Error:", round(mean_absolute_error(Y_test, predictions), 2), "minutes")

print("R2 Score:", round(r2_score(Y_test, predictions), 3) )

print("\nDELIVERY TIME ESTIMATOR")
print("------------------------")

distance = float(input("Enter the delivery distance (km): "))
if distance < 0:
    raise ValueError("Delivery distance cannot be negative.")

traffic_label = input(
    "Enter the traffic condition between (LOW, MEDIUM, HIGH): "
).strip().upper()
traffic_values = {"LOW": 0.2, "MEDIUM": 0.5, "HIGH": 0.8}
if traffic_label not in traffic_values:
    raise ValueError("Traffic condition must be LOW, MEDIUM, or HIGH.")
traffic = traffic_values[traffic_label]

weather = input(
    "Enter the weather condition (Sunny, Rainy, Snowy, Cloudy, Clear): "
).strip().capitalize()
valid_weather = {"Sunny", "Rainy", "Snowy", "Cloudy", "Clear"}
if weather not in valid_weather:
    raise ValueError("Weather condition is not valid.")

vehicle = input(
    "Enter the vehicle type (Bike, Car, Truck, Bicycle, Walking, Keke): "
).strip().capitalize()
valid_vehicles = {"Bike", "Car", "Truck", "Bicycle", "Walking", "Keke"}
if vehicle not in valid_vehicles:
    raise ValueError("Vehicle type is not valid.")

time_of_order = input(
    "Enter the time of order (Morning, Afternoon, Evening, Night): "
).strip().capitalize()
valid_order_times = {"Morning", "Afternoon", "Evening",}
if time_of_order not in valid_order_times:
    raise ValueError("Time of order is not valid.")

preparation = int(input("Enter the preparation time (minutes): "))
if preparation < 0:
    raise ValueError("Preparation time cannot be negative.")

new_delivery = pd.DataFrame([{
    "Distance_km": distance,
    "Traffic": traffic,
    "Weather": weather,
    "Vehicle_Type": vehicle,
    "Preparation_Time": preparation,
    "Time of delivery": data["Time of delivery"].mean(),
    "Time of order": time_of_order,
    "Time of day": "Weekday",
    "size of order": "Medium",
    "Experience": "Intermediate",
}])
print("TRAINING COLUMNS:")
print(x.columns.tolist())

print("\nNEW DELIVERY COLUMNS:")
print(new_delivery.columns.tolist())

print("\nMISSING COLUMNS:")
print(set(x.columns) - set(new_delivery.columns))

print("\nEXTRA COLUMNS:")
print(set(new_delivery.columns) - set(x.columns))

estimated_time = model.predict(new_delivery)[0]

print("\n-------------------")
print("DELIVERY ESTIMATOR")
print("---------------------")
print(f"Estimated delivery time: {round(estimated_time, 2)} minutes")

print("Estimated time in hour:", round(estimated_time / 60, 2), "hours")

print("----------------------")
