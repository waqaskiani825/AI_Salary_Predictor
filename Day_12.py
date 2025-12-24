# 🔥 DAY 12 – Feature Engineering & Encoding

# ===============================
# DAY 12: FEATURE ENGINEERING
# ===============================

# Import required libraries
import pandas as pd

# Load clean dataset
data = pd.read_csv("clean_data.csv")

# Show dataset
print("===== ORIGINAL DATA =====")
print(data)

# -------------------------------
# 1. LABEL ENCODING (TEXT → NUMBER)
# -------------------------------

# Convert City column into numbers
data["City_Label"] = data["City"].astype("category").cat.codes

print("\n===== AFTER LABEL ENCODING =====")
print(data[["City", "City_Label"]])

# -------------------------------
# 2. ONE-HOT ENCODING
# -------------------------------

# Convert City column into multiple binary columns
city_one_hot = pd.get_dummies(data["City"], prefix="City")

# Combine with original data
data = pd.concat([data, city_one_hot], axis=1)

print("\n===== AFTER ONE-HOT ENCODING =====")
print(data)

# -------------------------------
# 3. FEATURE SELECTION
# -------------------------------

# Select features for ML
X = data[["Age", "Salary"] + list(city_one_hot.columns)]

print("\n===== FINAL FEATURES FOR ML =====")
print(X)

# -------------------------------
# 4. SAVE FINAL DATA
# -------------------------------

X.to_csv("final_ml_data.csv", index=False)
print("\n✅ ML-ready data saved as final_ml_data.csv")

# -------------------------------
# 5. OFFLINE AI CHATBOT
# -------------------------------

print("\n===== Offline AI Chatbot =====")
print("Type 'exit' to end chat\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("AI: Great job! You're thinking like an AI Engineer 🚀")
        break

    elif "encoding" in user_input.lower():
        print("AI: Encoding converts text data into numbers so machines can learn.")

    elif "feature engineering" in user_input.lower():
        print("AI: Feature engineering means creating useful input data for ML models.")

    else:
        print("AI: Try asking about encoding or feature engineering.")
