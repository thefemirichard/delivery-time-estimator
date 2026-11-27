import pandas as pd

# Load dataset
df = pd.read_csv("datasetdata.csv")

# Clean column names
df.columns = df.columns.str.strip()

# Remove duplicate rows
df = df.drop_duplicates()

# Rename important columns
df = df.rename(columns={
    df.columns[2]: "Distance_km",
    df.columns[5]: "Order_hour",
    df.columns[11]: "Delivery_minutes"
})

# Clean distance column
df["Distance_km"] = (
    df["Distance_km"]
    .astype(str)
    .str.lower()
    .str.replace("kilometers", "", regex=False)
    .str.replace("kilometer", "", regex=False)
    .str.replace("km", "", regex=False)
    .str.strip()
)

# Convert distance to numeric
df["Distance_km"] = pd.to_numeric(
    df["Distance_km"],
    errors="coerce"
)
import re

def convert_to_minutes(value):
    value = str(value).lower().strip()

    match = re.fullmatch(
        r"(\d+(?:\.\d+)?)\s*(?:hours?|hrs?|hr)\s*(\d+)?",
        value
    )

    if match:
        hours = float(match.group(1))
        minutes = float(match.group(2) or 0)
        return hours * 60 + minutes

    hour_match = re.search(
        r"(\d+(?:\.\d+)?)\s*(?:hours?|hrs?|hr)",
        value
    )

    minute_match = re.search(
        r"(\d+(?:\.\d+)?)\s*(?:minutes?|mins?)",
        value
    )

    hours = float(hour_match.group(1)) if hour_match else 0
    minutes = float(minute_match.group(1)) if minute_match else 0

    if hour_match or minute_match:
        return hours * 60 + minutes

    try:
        return float(value)
    except ValueError:
        return pd.NA

df["Delivery_minutes"] = df["Delivery_minutes"].apply(
    convert_to_minutes
)

df["Delivery_minutes"] = pd.to_numeric(
    df["Delivery_minutes"],
    errors="coerce"
)
other_col = df.columns[10]

df[other_col] = (
    df[other_col]
    .astype(str)
    .str.strip()
    .str.lower()
    .replace("not sure", "0")
)

df[other_col] = pd.to_numeric(
    df[other_col],
    errors="coerce"
)
# Remove hrs and hour text
df["Order_hour"] = (
    df["Order_hour"]
    .astype(str)
    .str.lower()
    .str.replace("hours", "", regex=False)
    .str.replace("hour", "", regex=False)
    .str.replace("hrs", "", regex=False)
    .str.replace("hr", "", regex=False)
    .str.strip()
)

# Convert to numbers
df["Order_hour"] = pd.to_numeric(
    df["Order_hour"],
    errors="coerce"
)
# Save processed dataset
df.to_csv("processed_dataset.csv", index=False)
print("Data processing complete!")
print(df.head())
print("Final dataset shape:", df.shape)
