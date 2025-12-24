# 🟢 DAY 9 — MODULES & PACKAGES

#🧠 Concept (Simple)

# Module = Python file containing functions or classes

# Package = Collection of modules (folder with many modules)

# Example:

# # math = module → has sqrt(), sin()

# numpy = package → many modules for AI math


# Import math module
import math

# Use sqrt() function from math
print("Square root of 16 is:", math.sqrt(16))

# Use factorial function
print("Factorial of 5 is:", math.factorial(5))

# 🔹 STEP 2 — Using External Libraries

import numpy as np

# Create array
arr = np.array([1, 2, 3, 4, 5])
print("Array:", arr)

# Sum of array
print("Sum:", np.sum(arr))

# Mean of array
print("Mean:", np.mean(arr))

# Step 2c — Use pandas for AI data

import pandas as pd

# Create DataFrame
data = {
    "Name": ["Ahmed", "Ali", "Sara"],
    "Age": [25, 30, 22]
}
df = pd.DataFrame(data)
print(df)

# Access column
print("Names:", df["Name"])


#🔹 STEP 3 — Real AI Example with OpenAI 

# ===== Free offline AI chatbot =====
print("===== Welcome to Offline AI Chatbot =====")
print("Type 'exit' to end chat\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        print("Chat session ended. Goodbye!")
        break

    # Simple responses
    if "hello" in user_input.lower():
        print("AI: Hello! How can I help you today? 😊")
    elif "motivation" in user_input.lower() or "quote" in user_input.lower():
        print("AI: Believe in yourself. You are capable of amazing things!")
    else:
        print("AI: Sorry, I am still learning. Try asking hello or motivational quote.")




