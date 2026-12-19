
import pickle  as pkl
import pandas as pd

model = pkl.load("model.pkl")
df = pd.read_csv("your_test_data.csv")

# Apply the same dummy encoding used during training
df_encoded = pd.get_dummies(df, drop_first=True)

# Ensure exact column names and order match what the model saw at fit time
df_encoded = df_encoded.reindex(columns=model.feature_names_in_, fill_value=0)

preds = model.predict(df_encoded)
