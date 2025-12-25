# Day_20.py - Quick EDA & Visualizations 📊

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1️⃣ Load cleaned data
df = pd.read_csv("cleaned_data_day19.csv")  # From Day 19
print("First 5 rows of data: \n", df.head())  # Preview 👀

# 2️⃣ Basic Info & Stats
print("\nData Info: \n")
print(df.info())  # Datatypes & null counts ℹ️
print("\nSummary Statistics: \n")
print(df.describe())  # Numeric summary 🧾

# 3️⃣ Correlation check
print("\nCorrelation Matrix: \n")
print(df.corr())  # Correlation between numeric features ❤️

# 4️⃣ Visualizations
plt.figure(figsize=(6,4))
sns.heatmap(df.corr(), annot=True, cmap='coolwarm')  # Heatmap of correlation 🌡️
plt.title("Feature Correlation")
plt.show()

# 5️⃣ Distribution of Salary
plt.figure(figsize=(5,3))
sns.histplot(df['Salary'], kde=True, color='green')  # Salary distribution 💰
plt.title("Salary Distribution")
plt.show()

# 6️⃣ Pairplot (optional, small dataset)
sns.pairplot(df)
plt.show()
