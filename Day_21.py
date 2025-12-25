# Day_22.py - Model Training & Saving 🎯

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import joblib  # For saving the model 💾

# 1️⃣ Load processed data from Day 21
df = pd.read_csv("processed_data_day21.csv")
print("Loaded Data: \n", df.head(), "\n")  # Preview 👀

# 2️⃣ Split features & target
X = df.drop("Salary", axis=1)  # Features 🚀
y = df["Salary"]               # Target 💰

# 3️⃣ Split into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4️⃣ Initialize & train Random Forest Regressor
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
print("✅ Model training completed!\n")

# 5️⃣ Test the model on test set
y_pred = model.predict(X_test)
print("Predicted salaries:", y_pred)
print("Actual salaries   :", list(y_test), "\n")

# 6️⃣ Save the trained model
joblib.dump(model, "salary_model.pkl")
print("✅ Model saved as 'salary_model.pkl' 🎉")
