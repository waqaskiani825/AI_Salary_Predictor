# Day 26: File Handling & CSV 📄
import csv

# Write CSV
with open("employees.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "Age", "Salary"])
    writer.writerow(["Ahmed", 25, 50000])
    writer.writerow(["Sara", 30, 60000])

# Read CSV
with open("employees.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)
