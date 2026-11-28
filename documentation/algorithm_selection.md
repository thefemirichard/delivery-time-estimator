# Algorithm selection

Data: Lagos food-delivery file in `dataset/data.csv` (260 rows; see `dataset/source.md`).
Split: 208 training / 52 test rows, `random_state=42`.

| Algorithm | CV MAE (train, 5-fold) | Train MAE | Test MAE | Test RMSE | Test R2 |
|---|---|---|---|---|---|
| Linear Regression | 6.84 | 5.49 | 5.38 | 6.97 | 0.847 |
| Decision Tree | 7.65 | 0.29 | 5.49 | 7.06 | 0.843 |
| Random Forest | 6.2 | 2.29 | 5.39 | 7.22 | 0.836 |

**Rule used:** pick the lowest cross-validated MAE on the training data, so the
test set plays no part in the choice. With only a few hundred rows one split can
mislead, which is why 5-fold cross-validation is used.

**Chosen: Random Forest.** Linear Regression is the baseline; a straight line cannot
easily capture that the cost of each extra kilometre depends on traffic and vehicle.
A single Decision Tree tends to memorise; compare its train and test MAE above.
All numbers come from this small dataset and should be re-run when more data arrives.
