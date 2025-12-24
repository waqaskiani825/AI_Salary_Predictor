# ===============================
# DAY 13: FIRST ML MODEL
# ===============================

# Import libraries
import pandas as pd                      # Data handling
from sklearn.model_selection import train_test_split  # Split data
from sklearn.linear_model import LinearRegression      # ML model
from sklearn.metrics import mean_absolute_error        # Model evaluation

# Load ML-ready data
data = pd.read_csv("final_ml_data.csv")

# -------------------------------
# 1. DEFINE FEATURES & TARGET
# -------------------------------

# X = Input features (what model sees)
X = data.drop("Salary", axis=1)

# y = Output / target (what model predicts)
y = data["Salary"]

# -------------------------------
# 2. SPLIT DATA (TRAIN / TEST)
# -------------------------------

# 80% training, 20% testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# -------------------------------
# 3. TRAIN MODEL
# -------------------------------

model = LinearRegression()   # Create model
model.fit(X_train, y_train) # Train model

# -------------------------------
# 4. MAKE PREDICTIONS
# -------------------------------

predictions = model.predict(X_test)

# -------------------------------
# 5. EVALUATE MODEL
# -------------------------------

error = mean_absolute_error(y_test, predictions)

print("===== MODEL RESULTS =====")
print("Actual Salaries:   ", list(y_test))
print("Predicted Salaries:", predictions)
print("Mean Absolute Error:", error)

# -------------------------------
# 6. USER INPUT PREDICTION
# -------------------------------

print("\n===== Predict Salary =====")

age = float(input("Enter Age: "))

# Create empty city features
city_features = {col: 0 for col in X.columns if "City_" in col}

print("\nAvailable Cities:")
for city in city_features:
    print("-", city.replace("City_", ""))

city_input = input("\nEnter City: ")

# Activate selected city
for col in city_features:
    if city_input.lower() in col.lower():
        city_features[col] = 1

# Prepare input for model
user_data = pd.DataFrame([[age] + list(city_features.values())],
                         columns=["Age"] + list(city_features.keys()))

predicted_salary = model.predict(user_data)

print("\n💰 Predicted Salary:", round(predicted_salary[0], 2))
