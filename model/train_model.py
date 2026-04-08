import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import joblib

data = pd.read_csv("../data/data.csv")

X = data[['pm25','pm10','no2','co']]

# Approx AQI formula
y = (data['pm25']*0.5 + data['pm10']*0.3 + data['no2']*0.2)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = LinearRegression()
model.fit(X_train, y_train)

joblib.dump(model, "model.pkl")

print("✅ Model trained")