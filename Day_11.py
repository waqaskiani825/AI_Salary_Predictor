# ===============================
# DAY 11: DATA CLEANING
# ===============================

# Import pandas
import pandas as pd

# Read dirty CSV file
data = pd.read_csv("dirty_data.csv")

# Show original data
print("===== ORIGINAL DATA =====")
print(data)

# -------------------------------
# 1. FIX MISSING VALUES
# -------------------------------

# Fill missing City with 'Unknown'
data["City"] = data["City"].fillna("Unknown")

# Convert Age to numeric (invalid becomes NaN)
data["Age"] = pd.to_numeric(data["Age"], errors="coerce")

# Fill missing Age with average age
data["Age"] = data["Age"].fillna(data["Age"].mean())

# Fill missing Salary with median salary
data["Salary"] = data["Salary"].fillna(data["Salary"].median())

# -------------------------------
# 2. CLEAN TEXT DATA
# -------------------------------

# Convert Name to proper format (Ahmed → Ahmed)
data["Name"] = data["Name"].str.title()

# -------------------------------
# 3. FINAL CLEAN DATA
# -------------------------------

print("\n===== CLEANED DATA =====")
print(data)

# -------------------------------
# 4. SAVE CLEAN DATA
# -------------------------------

data.to_csv("clean_data.csv", index=False)
print("\n✅ Clean data saved as clean_data.csv")

# -------------------------------
# 5. OFFLINE AI CHATBOT
# -------------------------------

print("\n===== Offline AI Chatbot =====")
print("Type 'exit' to end chat\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("AI: Goodbye! Keep learning AI 🚀")
        break

    elif "data cleaning" in user_input.lower():
        print("AI: Data cleaning means fixing missing, wrong, or messy data before ML.")
    
    elif "ai engineer" in user_input.lower():
        print("AI: AI Engineers clean data, build models, and deploy AI systems.")

    else:
        print("AI: I'm learning. Try asking about data cleaning or AI engineer.")
