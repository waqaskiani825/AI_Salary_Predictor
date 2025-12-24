# ===============================
# DAY 15: MODEL SAVING & LOADING
# ===============================

# Import required libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_absolute_error
import joblib  # For saving & loading models

# -------------------------------
# 1. LOAD DATA
# -------------------------------

data = pd.read_csv("final_ml_data.csv")

X = data.drop("Salary", axis=1)
y = data["Salary"]

# -------------------------------
# 2. TRAIN MODEL (ONCE)
# -------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

model = DecisionTreeRegressor(
    max_depth=3,
    random_state=42
)

model.fit(X_train, y_train)

# Evaluate model
predictions = model.predict(X_test)
error = mean_absolute_error(y_test, predictions)

print("Model trained successfully!")
print("Model Error:", error)

# -------------------------------
# 3. SAVE MODEL
# -------------------------------

joblib.dump(model, "salary_model.pkl")
print("\n✅ Model saved as salary_model.pkl")

# -------------------------------
# 4. LOAD MODEL
# -------------------------------

loaded_model = joblib.load("salary_model.pkl")
print("✅ Model loaded successfully")

# -------------------------------
# 5. USER PREDICTION
# -------------------------------

print("\n===== Salary Prediction =====")

age = float(input("Enter Age: "))

# Prepare city features
city_features = {col: 0 for col in X.columns if "City_" in col}

print("\nAvailable Cities:")
for city in city_features:
    print("-", city.replace("City_", ""))

city_input = input("\nEnter City: ")

for col in city_features:
    if city_input.lower() in col.lower():
        city_features[col] = 1

user_input = pd.DataFrame(
    [[age] + list(city_features.values())],
    columns=["Age"] + list(city_features.keys())
)

predicted_salary = loaded_model.predict(user_input)

print("\n💰 Predicted Salary:", round(predicted_salary[0], 2))
