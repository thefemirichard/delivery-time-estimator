# System scope

Owner: Scoping & Requirements members

## In scope

- A regression model trained on the Kaggle Food Delivery Dataset
- A Streamlit app that takes delivery details and shows estimated minutes
- Evaluation with MAE, RMSE and R2 on held-out data

## Out of scope

- Live traffic or weather feeds
- Real map routing
- Deployment to a public server (unless agreed later)

## Decisions to make now

- **When is the prediction made?** The app predicts before the delivery, so every input must be known at that moment. Decide whether the pickup wait (known only after pickup) can be used.
- **Inputs the user enters:** (list them; the dataset has no order-size column)
- **Data limit:** the data is from Indian cities; say so in the report.
