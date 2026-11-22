# System scope

Owner: Scoping & Requirements members

## In scope

- A regression model for delivery time in Nigeria, trained on Nigerian data collected by the group (`dataset/data.csv`). The Kaggle dataset (India) is used only to build the pipeline and compare
- A Streamlit app that takes delivery details and shows estimated minutes
- Evaluation with MAE, RMSE and R2 on held-out data

## Out of scope

- Live traffic or weather feeds
- Real map routing
- Deployment to a public server (unless agreed later)

## Decisions to make now

- **When is the prediction made?** The app predicts before the delivery, so every input must be known at that moment. Decide whether the pickup wait (known only after pickup) can be used.
- **Inputs the user enters:** (list them; use the Nigerian fields in `dataset/source.md`: city/area, distance, go-slow traffic, weather, time of day, day type, vehicle, address type, order size, extra drops)
- **Data limit:** Nigerian data will be small (hundreds of rows), so use cross-validation. Kaggle scores are Indian and reference-only; never report them as Nigerian results.
