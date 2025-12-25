# Day_21.py - Preprocessing & Encoding Categorical Features ✨

import pandas as pd
from sklearn.preprocessing import LabelEncoder

# 1️⃣ Load cleaned data from Day 20
df = pd.read_csv("cleaned_data_day19.csv")  # Your cleaned data
print("Original Data: \n", df.head(), "\n")  # Preview first 5 rows 👀

# 2️⃣ Handle missing values (numeric already handled in Day 19)
# For categorical columns, fill missing with mode
cat_cols = df.select_dtypes(include='object').columns  # Identify categorical columns 🏷️
for col in cat_cols:
    df[col].fillna(df[col].mode()[0], inplace=True)  # Fill missing with mode 💡

print("After filling categorical missing values:\n", df.head(), "\n")

# 3️⃣ Encode categorical features using LabelEncoder 🔢
le = LabelEncoder()
for col in cat_cols:
    df[col] = le.fit_transform(df[col])

print("After Encoding Categorical Features:\n", df.head(), "\n")

# 4️⃣ Quick check
print("Data Info: \n")
print(df.info())

# 5️⃣ Save processed data for next steps
df.to_csv("processed_data_day21.csv", index=False)
print("\n✅ Data preprocessing done and saved as 'processed_data_day21.csv'")
