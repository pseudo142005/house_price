import pandas as pd
import joblib

model = joblib.load("model.pkl")
df = pd.read_csv("data/houses.csv")

preds = model.predict(df)
for i, price in enumerate(preds):
    print(f"Row {i}: predicted_price={price:.2f}")
