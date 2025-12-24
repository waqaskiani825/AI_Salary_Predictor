#  DAY 16 – Build Your First AI API 

# ===============================
# DAY 16: AI API WITH FLASK
# ===============================

# Import required libraries
from flask import Flask, request, jsonify
import joblib
import pandas as pd

# Create Flask app
app = Flask(__name__)

# Load trained model
model = joblib.load("salary_model.pkl")

# Define expected input features
feature_columns = ["Age",
                   "City_Berlin",
                   "City_London",
                   "City_New York",
                   "City_Paris",
                   "City_Unknown"]

# -------------------------------
# HOME ROUTE
# -------------------------------

@app.route("/")
def home():
    return "AI Salary Prediction API is running!"

# -------------------------------
# PREDICTION ROUTE
# -------------------------------

@app.route("/predict", methods=["POST"])
def predict():
    # Get JSON data from request
    data = request.get_json()

    # Get age
    age = data.get("Age")

    # Initialize city features with 0
    city_features = dict.fromkeys(feature_columns[1:], 0)

    # Activate selected city
    city = data.get("City")
    for col in city_features:
        if city.lower() in col.lower():
            city_features[col] = 1

    # Prepare input DataFrame
    input_data = pd.DataFrame(
        [[age] + list(city_features.values())],
        columns=feature_columns
    )

    # Make prediction
    prediction = model.predict(input_data)

    # Return result as JSON
    return jsonify({
        "Predicted Salary": round(float(prediction[0]), 2)
    })

# -------------------------------
# RUN SERVER
# -------------------------------

if __name__ == "__main__":
    app.run(debug=True)
