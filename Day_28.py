# Day 28: Error Handling ⚠️

def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Cannot divide by zero"
    except TypeError:
        return "Inputs must be numbers"
    finally:
        print("Execution completed")

print(divide(10, 2))
print(divide(10, 0))
print(divide("10", 2))
