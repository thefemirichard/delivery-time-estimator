# Data collection form (Lagos deliveries)

Owner: Dataset Collection. Written by Scoping so the form can be built straight away.

Goal: 100 rows minimum, 150+ if possible. One row = one real delivery. Save rows to `dataset/data.csv` using the headers in `dataset/data_template.csv`.

## How to collect

1. Build a Google Form with the questions below (use dropdowns so spellings stay identical).
2. Send it to every group member, classmates, family and friends who order food or parcels. Each person can submit several deliveries.
3. Export the responses as CSV, rename the columns to the names in the table, and save as `dataset/data.csv`.
4. Ask the Review & Completion Checker to spot-check 10 rows.

## Questions (one per column)

| Column | Form question | Answer type |
| --- | --- | --- |
| `distance_km` | Roughly how far was the delivery, in km? (check Google Maps) | Number |
| `zone` | Where was the delivery? | Dropdown: island, mainland, outer |
| `traffic` | How was the go-slow on the way? | Dropdown: low, medium, high, standstill |
| `weather` | What was the weather? | Dropdown: clear, cloudy, rain, haze |
| `order_hour` | At what hour was the order placed? (0 to 23) | Number |
| `day_type` | Was it a weekday, weekend or public holiday? | Dropdown |
| `vehicle` | What did the rider use? | Dropdown: bike, keke, car, bicycle |
| `address_type` | Was the address exact or a landmark? | Dropdown: exact, landmark |
| `order_size` | How big was the order? | Dropdown: small, medium, large |
| `extra_drops` | How many other deliveries did the rider make on that trip? (0 to 3, "not sure" counts as 0) | Number |
| `time_taken` | Minutes from placing the order to receiving it | Number |

## Rules

- Time taken always means **order placed to delivered**. Not pickup to delivered.
- No names, phone numbers or home addresses. Do not add those questions.
- Ask permission before using anyone's records. Say in the form's first line that answers are used for a class project.
- Round `time_taken` to the nearest minute.
- Only record deliveries in Lagos.

## If real rows run short

Add clearly labelled simulated rows (for example more distance and heavy go-slow mean longer time, with some random noise) and mark them with a note in `dataset/source.md`. The report must say how many rows are real and how many are simulated. Real rows come first; never present simulated data as real.
