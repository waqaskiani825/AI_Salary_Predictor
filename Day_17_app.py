# ===============================
# DAY 17: AI WEB APP
# ===============================

from flask import Flask, render_template, request
import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor

# Create Flask app
app = Flask(__name__)

# -------------------------------
# LOAD OR CREATE MODEL PIPELINE
# -------------------------------

# Option 1: Load pre-trained pipeline if you have one
# model = joblib.load("salary_model_pipeline.pkl")

# Option 2: Create a pipeline (example)
# You should replace this with your trained model if available
categorical_cols = ['Name', 'City']
numeric_cols = ['Age']

preprocessor = ColumnTransformer(
    transformers=[
        ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_cols)
    ],
    remainder='passthrough'  # keep numeric columns
)

# RandomForestRegressor as example
model = Pipeline([
    ('preprocessor', preprocessor),
    ('regressor', RandomForestRegressor(n_estimators=100, random_state=42))
])

# Example training data (replace with your real training)
data = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'City': ['Berlin', 'London', 'New York', 'Paris'],
    'Age': [25, 30, 35, 40],
    'Salary': [50000, 60000, 70000, 80000]
})

X = data[['Name', 'City', 'Age']]
y = data['Salary']

# Fit pipeline
model.fit(X, y)

# -------------------------------
# FLASK ROUTE
# -------------------------------
@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    message = ""

    if request.method == "POST":
        try:
            # Get user input
            name = request.form["name"].strip()
            city = request.form["city"].strip()
            age = float(request.form["age"])

            # Prepare input DataFrame
            user_data = pd.DataFrame([[name, city, age]], columns=['Name', 'City', 'Age'])

            # Predict
            prediction = round(model.predict(user_data)[0], 2)

        except Exception as e:
            message = f"Error: {str(e)}"

    return render_template("index.html", prediction=prediction, message=message)

# -------------------------------
# RUN APP
# -------------------------------
if __name__ == "__main__":
    app.run(debug=True)
