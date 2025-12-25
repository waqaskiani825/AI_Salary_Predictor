# Day_23.py - Flask Web App for Salary Prediction 🌐

from flask import Flask, render_template, request
import pandas as pd
import joblib

# 1️⃣ Initialize Flask app
app = Flask(__name__)

# 2️⃣ Load trained model from Day 22
model = joblib.load("salary_model.pkl")  # 💾

# 3️⃣ Define mapping for categorical 'City'
city_mapping = {
    "New York": 0,
    "London": 1,
    "Paris": 2,
    "Berlin": 3,
    "Other": 4
}

# 4️⃣ Home route – render HTML form
@app.route("/")
def home():
    return render_template("index.html")  # HTML form with Age & City input 📝

# 5️⃣ Predict route – handle form submission
@app.route("/predict", methods=["POST"])
def predict():
    try:
        # Get user input from form
        age = int(request.form["age"])
        city = request.form["city"]
        city_encoded = city_mapping.get(city, 4)  # Default to 'Other' 🏙️

        # Prepare input for model
        input_df = pd.DataFrame([[age, city_encoded]], columns=["Age", "City"])
        
        # Predict salary
        prediction = model.predict(input_df)[0]
        return render_template("index.html", prediction_text=f"💰 Predicted Salary: ${prediction:.2f}")
    
    except Exception as e:
        return f"Error: {e}"

# 6️⃣ Run the app
if __name__ == "__main__":
    app.run(debug=True)
