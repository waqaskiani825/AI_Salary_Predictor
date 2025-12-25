# Day 24: Inheritance & Polymorphism 🔥

# Parent class
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def work(self):
        return f"{self.name} is working"

# Child class
class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    # Polymorphism: Override work
    def work(self):
        return f"{self.name} is managing a team of {self.team_size} people"

# Objects
emp = Employee("Ali", 40000)
mgr = Manager("Sara", 80000, 5)

print(emp.work())
print(mgr.work())
