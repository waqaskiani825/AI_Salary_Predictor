# Day_19.py - Data Cleaning & Preprocessing 🚀

import pandas as pd
from sklearn.preprocessing import LabelEncoder

# 1️⃣ Load dataset
df = pd.read_csv("dirty_data.csv")  # Replace with your file path
print("Original Data: \n", df.head())  # Preview first 5 rows 👀

# 2️⃣ Convert numeric columns properly (non-numeric -> NaN)
df['Age'] = pd.to_numeric(df['Age'], errors='coerce')  # 'thirty' becomes NaN 🧮

# 3️⃣ Handle missing values
df['Age'].fillna(df['Age'].mean(), inplace=True)       # Numeric: fill with mean 🟢
df['Salary'].fillna(df['Salary'].mean(), inplace=True) # Numeric: fill with mean 💰
df['City'].fillna('Unknown', inplace=True)            # Categorical: fill with 'Unknown' 🌍
df['Name'].fillna('Unknown', inplace=True)            # Categorical: fill with 'Unknown' 📝

# 4️⃣ Encode categorical variables
le = LabelEncoder()
for col in df.select_dtypes(include='object'):  # Only object type columns 🔤
    df[col] = le.fit_transform(df[col])
    
# 5️⃣ Quick check
print("\nCleaned Data: \n", df.head())  # Cleaned first 5 rows ✨
print("\nData Info: \n")
print(df.info())  # Info about datatypes and nulls ℹ️
print("\nStatistics: \n")
print(df.describe())  # Summary statistics 🧾

# 6️⃣ Save cleaned data (optional)
df.to_csv("cleaned_data_day19.csv", index=False)  # Save cleaned data 💾

