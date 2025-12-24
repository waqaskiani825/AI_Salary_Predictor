# 🟢 DAY 7 — FUNCTIONS IN PYTHON

# 🧠 Concept (Simple)

# A function is like a machine:

#you give input → machine processes → gives output

# Benefits:

#1️⃣ Reusable → write once, use many times
#2️⃣ Organized → keeps code clean
#3️⃣ Makes AI pipelines efficient

# 🔹 STEP 2 — Create a Simple Function
# Function to greet user
def greet():               # define a function called greet
    print("Hello! Welcome to AI Engineering!")  # what function does

# Call the function
greet()                    # run the function

#🔹 STEP 2 — Function with Input (Parameter)

# Function to greet user by name
def greet_user(name):          # name is input parameter
    print(f"Hello {name}! Welcome to AI Engineering!")

# Call function with different names
greet_user("Ahmed")
greet_user("Ali")

# 🔹 STEP 3 — Function with Return Value

# Function to add two numbers
def add_numbers(a, b):         # input parameters a, b
    return a + b               # return the result

# Store result in a variable
result = add_numbers(10, 5)
print(f"The sum is: {result}")

#🔹 STEP 4 — Real AI Example

# Function to simulate AI agent answering
def ai_response(user_input):
    if user_input == "hello":
        return "Hi there! How can I help you? 🤖"
    elif user_input == "bye":
        return "Goodbye! See you soon! 👋"
    else:
        return "I didn't understand that 😕"

# Test AI agent
print(ai_response("hello"))
print(ai_response("bye"))
print(ai_response("AI"))
