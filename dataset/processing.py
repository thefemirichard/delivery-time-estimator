
import pandas as pd
import re

# 1. Load dataset
df = pd.read_csv("datasetdata.csv")

# 2. Clean column names
df.columns = df.columns.str.strip()

# 3. Remove duplicate records
df = df.drop_duplicates()

# 4. Rename columns using the actual survey questions
df = df.rename(columns={
    df.columns[1]: "zone",
    df.columns[2]: "distance_km",
    df.columns[3]: "traffic",
    df.columns[4]: "weather",
    df.columns[5]: "order_hour",
    df.columns[6]: "day_type",
    df.columns[7]: "vehicle",
    df.columns[8]: "address_type",
    df.columns[9]: "order_size",
    df.columns[10]: "extra_drops",
    df.columns[11]: "time_taken"
})


# 5. Clean distance
def clean_distance(value):

    if pd.isna(value):
        return pd.NA

    value = str(value).lower().strip()

    value = (
        value.replace("kilometers", "")
        .replace("kilometer", "")
        .replace("km", "")
    )

    try:
        return float(value.strip())
    except ValueError:
        return pd.NA


df["distance_km"] = df["distance_km"].apply(clean_distance)


# 6. Clean order hour
def clean_order_hour(value):

    if pd.isna(value):
        return pd.NA

    value = str(value).lower().strip()

    if value == "":
        return pd.NA

    # Handle noon and midnight
    if "noon" in value:
        return 12

    if "midnight" in value:
        return 0

    # Minute-only answers are not valid hour answers
    if re.search(r"\bmins?\b|\bminutes?\b", value):
        return pd.NA

    # Identify AM or PM
    is_pm = "pm" in value
    is_am = "am" in value

    # Extract the first number
    match = re.search(r"\d+", value)

    if not match:
        return pd.NA

    hour = int(match.group())

    # Convert AM/PM to 24-hour format
    if is_pm and hour < 12:
        hour += 12

    elif is_am and hour == 12:
        hour = 0

    # Check valid hour range
    if 0 <= hour <= 23:
        return hour

    return pd.NA


df["order_hour"] = df["order_hour"].apply(clean_order_hour)


# 7. Convert delivery time into minutes
def convert_to_minutes(value):

    if pd.isna(value):
        return pd.NA

    value = str(value).lower().strip()

    if value == "":
        return pd.NA

    # Approximate answers
    if "almost an hour" in value:
        return 55

    if "about an hour" in value or "around an hour" in value:
        return 60

    # Handle ranges such as 40-60
    range_match = re.search(
        r"(\d+(?:\.\d+)?)\s*[-–]\s*(\d+(?:\.\d+)?)\s*"
        r"(days?|hours?|hrs?|hr|minutes?|mins?)?",
        value
    )

    if range_match:

        first = float(range_match.group(1))
        second = float(range_match.group(2))
        unit = range_match.group(3) or "minutes"

        midpoint = (first + second) / 2

        if "day" in unit:
            return midpoint * 1440

        elif "hour" in unit or "hr" in unit:
            return midpoint * 60

        return midpoint

    # Handle days
    day_match = re.search(
        r"(\d+(?:\.\d+)?)\s*days?",
        value
    )

    # Handle hours
    hour_match = re.search(
        r"(\d+(?:\.\d+)?)\s*(?:hours?|hrs?|hr)",
        value
    )

    # Handle minutes
    minute_match = re.search(
        r"(\d+(?:\.\d+)?)\s*(?:minutes?|mins?|min)",
        value
    )

    days = float(day_match.group(1)) if day_match else 0
    hours = float(hour_match.group(1)) if hour_match else 0
    minutes = float(minute_match.group(1)) if minute_match else 0

    if day_match or hour_match or minute_match:
        return (days * 1440) + (hours * 60) + minutes

    # Handle answers such as 30+
    plus_match = re.fullmatch(r"(\d+(?:\.\d+)?)\s*\+", value)

    if plus_match:
        return float(plus_match.group(1))

    # Handle plain numerical values
    try:
        return float(value)
    except ValueError:
        return pd.NA


df["time_taken"] = df["time_taken"].apply(convert_to_minutes)


# 8. Clean extra deliveries
def clean_extra_drops(value):

    if pd.isna(value):
        return 0

    value = str(value).strip().lower()

    if value in ["", "not sure"]:
        return 0

    # Accept only clear numerical answers from 0 to 3
    match = re.fullmatch(r"\d+", value)

    if match:
        number = int(value)

        if 0 <= number <= 3:
            return number

    # Ambiguous or out-of-range answers remain missing
    return pd.NA


df["extra_drops"] = df["extra_drops"].apply(clean_extra_drops)


# 9. Clean address type
def clean_address(value):

    if pd.isna(value):
        return "landmark"

    value = str(value).strip().lower()

    # Explicit exact-address responses
    if value in [
        "yes",
        "exact",
        "exact address",
        "exactaddress"
    ]:
        return "exact"

    # Everything else is classified as landmark
    return "landmark"


df["address_type"] = df["address_type"].apply(clean_address)


# 10. Convert numerical columns
df["distance_km"] = pd.to_numeric(
    df["distance_km"], errors="coerce"
)

df["order_hour"] = pd.to_numeric(
    df["order_hour"], errors="coerce"
)

df["time_taken"] = pd.to_numeric(
    df["time_taken"], errors="coerce"
)

df["extra_drops"] = pd.to_numeric(
    df["extra_drops"], errors="coerce"
)


# 11. Arrange columns in the required order
df = df[
    [
        "distance_km",
        "zone",
        "traffic",
        "weather",
        "order_hour",
        "day_type",
        "vehicle",
        "address_type",
        "order_size",
        "extra_drops",
        "time_taken"
    ]
]


# 12. Save processed dataset
df.to_csv("processed_dataset.csv", index=False)


# 13. Display results
print("Data processing complete!")

print("\nFirst five rows:")
print(df.head())

print("\nFinal dataset shape:")
print(df.shape)
