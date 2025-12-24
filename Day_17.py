# 🔥 DAY 17 – Build a REAL AI Web App (Frontend + Backend)
# Today you’ll convert your AI API into a WEBSITE 💻
# This is portfolio + job-winning skill.

# ===============================
# DAY 17: AI WEB APP
# ===============================

from flask import Flask, render_template, request
import joblib
import pandas as pd

# Create Flask app
app = Flask(__name__)

# Load trained model
model = joblib.load("salary_model.pkl")

# Feature columns (must match training)
feature_columns = [
    "Age",
    "City_Berlin",
    "City_London",
    "City_New York",
    "City_Paris",
    "City_Unknown"
]

# -------------------------------
# HOME PAGE
# -------------------------------

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None

    if request.method == "POST":
        # Get user input
        age = float(request.form["age"])
        city = request.form["city"]

        # Create city feature dictionary
        city_features = dict.fromkeys(feature_columns[1:], 0)

        for col in city_features:
            if city.lower() in col.lower():
                city_features[col] = 1

        # Prepare input for model
        user_data = pd.DataFrame(
            [[age] + list(city_features.values())],
            columns=feature_columns
        )

        # Predict salary
        prediction = round(model.predict(user_data)[0], 2)

    return render_template("index.html", prediction=prediction)

# -------------------------------
# RUN APP
# -------------------------------

if __name__ == "__main__":
    app.run(debug=True)
