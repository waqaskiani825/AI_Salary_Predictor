# Day 25: Decorators & Class Methods 🛠️

class Employee:
    raise_percentage = 1.1  # Class variable

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    # Instance method
    def apply_raise(self):
        self.salary = int(self.salary * self.raise_percentage)

    # Class method
    @classmethod
    def set_raise_percentage(cls, amount):
        cls.raise_percentage = amount

    # Static method
    @staticmethod
    def is_workday(day):
        return day.weekday() < 5

emp = Employee("John", 50000)
print(f"Salary before raise: {emp.salary}")
emp.apply_raise()
print(f"Salary after raise: {emp.salary}")

# Change raise percentage
Employee.set_raise_percentage(1.2)
emp.apply_raise()
print(f"Salary after new raise: {emp.salary}")

import datetime
my_day = datetime.date(2025, 12, 25)
print(f"Is workday? {Employee.is_workday(my_day)}")
