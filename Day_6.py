# 🟢 DAY 6 — DICTIONARIES IN PYTHON

#🔹 STEP 1 — Create a Dictionary

# Store user information
user = {                 # Create a dictionary called 'user'
    "name": "Ahmed",     # Key = "name", Value = "Ahmed"
    "age": 25,           # Key = "age", Value = 25
    "is_student": True   # Key = "is_student", Value = True
}

print(user)  # Show dictionary on terminal


#🔹 STEP 2 — Access Items by Key
print(user["name"])       # Access value of key 'name'
print(user["age"])        # Access value of key 'age'

#🔹 STEP 3 — Add / Update Items
# Add a new key-value pair
user["country"] = "Pakistan"
print(user)

# Update an existing value
user["age"] = 26
print(user)


# 🔹 STEP 4 — Remove Items
# Remove a key-value pair
user.pop("is_student")  
print(user)

# 🔹 STEP 5 — Loop Through Dictionary
for key, value in user.items():  # Loop through keys and values
    print(f"{key} -> {value}")

#🔹 STEP 6 — Real AI Example

# AI Agent storing user preferences
preferences = {
    "language": "English",
    "theme": "Dark Mode",
    "notifications": True
}

# AI reads preferences
for key, value in preferences.items():
    print(f"AI Agent: {key} = {value}")

