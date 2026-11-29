# Problem statement

Owner: Scoping & Requirements (Femi). Status: final, ready for the group.

- **Problem:** Customers who order food or parcels in Lagos do not know how long the delivery will really take. Go-slow (heavy traffic), rain and long distances make a fixed "30 to 45 minutes" promise unreliable.
- **Goal:** Estimate the delivery time, in minutes, before the delivery starts.
- **ML task:** Regression (the answer is a number).
- **Data:** Past Lagos deliveries with the real time taken, collected by the group (`dataset/data.csv`). The Kaggle Food Delivery Dataset (India) is a reference only, used to build the pipeline and compare.
- **Target:** `time_taken` = minutes from the moment the order is placed to the moment it is delivered.
- **Output:** Estimated delivery time in minutes, shown in a Streamlit app.
- **Example:** An order of medium size, 8 km away, with high go-slow in the evening rush and rain, delivered by bike, is estimated at about 70 minutes. (Illustration only; the real number comes from the model.)

## Why this matters and who benefits

Delivery in Nigerian cities depends on things a simple timetable ignores: go-slow, rain, the time of day, whether the address is exact or only a landmark, and whether the rider is carrying other orders. A model that learns from real deliveries can give a more honest estimate than a fixed promise.

Customers get a realistic wait time and can plan around it. Restaurants and dispatchers can set better expectations, cut complaints and decide when to add riders. Our project is a small version of this: it shows how past delivery data can be turned into a useful estimate.

## Limits

- Data will be small (hundreds of rows), collected by the group, so the model is a learning project, not a production system.
- Results describe Lagos only. They are not valid for other cities.
- Kaggle (India) scores are reference only and are never reported as Nigerian results.
