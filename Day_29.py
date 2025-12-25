# Day 29: Generators & Iterators 🔄

# Generator function
def squares(n):
    for i in range(n):
        yield i**2  # Yield one value at a time

# Use generator
for sq in squares(5):
    print(sq)

