# Testing results

Model: **Random Forest** (scored on 52 held-out deliveries it never saw while learning).

| Metric | Value |
|---|---|
| MAE (lead metric) | 5.39 min |
| RMSE | 7.22 min |
| R2 | 0.836 |
| Train MAE | 2.29 min |
| Test minus train MAE | 3.1 min |

80% of test estimates were within 8.3 min of the real time.
The app shows this as its "typical range".

## Limits to state in the report
- Small sample (260 rows): scores can move a lot with a different split.
- Prep time is not used (it is not known when the order is placed).
- Rare areas have few rows; unseen areas are ignored by the encoder rather than crashing.
- Traffic is fully determined by time of day in this file, so the model cannot
  separate the two effects.
- Present every prediction as an estimate and say which data it came from.
