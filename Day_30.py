# Day 30: Mini Project 💻

import csv, json

# Step 1: Read CSV
employees = []
with open("employees.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        # Convert salary & age to int
        row["Age"] = int(row["Age"])
        row["Salary"] = int(row["Salary"])
        employees.append(row)

# Step 2: Save to JSON
with open("employees.json", "w") as f:
    json.dump(employees, f, indent=4)

# Step 3: Basic Analysis
salaries = [emp["Salary"] for emp in employees]
average_salary = sum(salaries)/len(salaries)
print(f"Average Salary: ${average_salary}")

ages = [emp["Age"] for emp in employees]
print(f"Max Age: {max(ages)}, Min Age: {min(ages)}")
