# Day 23: Python OOP Basics 🐍

# Define a simple class
class Employee:
    # Constructor
    def __init__(self, name, age, salary):
        self.name = name  # Employee name
        self.age = age    # Employee age
        self.salary = salary  # Employee salary

    # Method to display info
    def show_info(self):
        return f"Name: {self.name}, Age: {self.age}, Salary: ${self.salary}"

# Create objects
emp1 = Employee("Ahmed", 25, 50000)
emp2 = Employee("Emily", 30, 60000)

# Access method
print(emp1.show_info())
print(emp2.show_info())
