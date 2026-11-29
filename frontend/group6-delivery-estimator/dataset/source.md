# Data source and limits

**File:** `data.csv` (260 rows, 10 columns), converted from `lagos_food_delivery.xlsx`.

## Where it came from - Dataset member must confirm
The file was described as created in an earlier chat session, not collected by the
group from real deliveries. If it was generated from rules rather than recorded from
real orders, it is **simulated data**: the guide (section 2, option 4) says it is fine
for testing code but must never be presented as Nigerian data. Label every result
that uses it as "simulated Lagos data" until real rows replace it.

Signs that it is rule-generated: traffic is fully determined by time of day, and
speed within each time-of-day and vehicle group is very tightly clustered.

## Columns
| Column | Meaning | Used as input? |
|---|---|---|
| order_id | Unique order number | No (predicts nothing) |
| pickup_area, dropoff_area | Lagos areas | Yes |
| distance_km | Pick-up to drop-off distance | Yes |
| time_of_day | Evening rush, Midday, Morning off-peak, Late night | Yes |
| traffic | Light, Moderate, Heavy (same information as time_of_day here) | Yes |
| vehicle | Motorbike or Car | Yes |
| ride_time_min | Minutes on the road | **No - leaks the answer** |
| restaurant_prep_min | Minutes the restaurant took | No by default (see `USE_PREP_TIME` in `src/preprocessing.py`) |
| total_delivery_time_min | **Target**: ride time + prep time | Target |

## Limits
- Only 2 vehicle types; no keke or bicycle, no weather, day type or order size columns.
- Only 32 pickup/drop-off routes appear; other routes need a typed distance.
- Rare areas (for example Banana Island, Oniru) have 2 rows each.
- Replace with group-collected Nigerian rows using the same columns, then re-run
  `python src/train_model.py`.
