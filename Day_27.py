# Day 27: JSON Handling 🗂️
import json

# Data
employee = {"name": "Emily", "age": 28, "salary": 70000}

# Write JSON
with open("employee.json", "w") as f:
    json.dump(employee, f)

# Read JSON
with open("employee.json", "r") as f:
    data = json.load(f)
    print(data)
