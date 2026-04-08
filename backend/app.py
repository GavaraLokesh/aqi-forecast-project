from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import numpy as np

app = Flask(__name__)
CORS(app)

model = joblib.load("../model/model.pkl")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    arr = np.array([[data['pm25'], data['pm10'], data['no2'], data['co']]])
    pred = model.predict(arr)

    return jsonify({"aqi": round(float(pred[0]),2)})

if __name__ == "__main__":
    app.run(debug=True)