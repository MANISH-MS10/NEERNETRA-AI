import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
from xgboost import XGBRegressor
import joblib

data = pd.read_csv("data/water_data.csv")

X = data[["temperature", "rainfall", "occupancy"]]
y = data["water_demand"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = XGBRegressor()
model.fit(X_train, y_train)

preds = model.predict(X_test)

print("MAE:", mean_absolute_error(y_test, preds))

joblib.dump(model, "model/water_model.pkl")