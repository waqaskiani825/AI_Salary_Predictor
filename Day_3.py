# 🟢 DAY 3 — IF / ELSE (Decision Making)
# 🧠 Concept (Very Simple)

# if → “IF this is TRUE, do something”

# else → “IF NOT TRUE, do something else”

# Think like:

#  “If it’s raining, I take an umbrella. Else, I wear sunglasses.”


#  🧠 STEP 2 — IF / ELSE Example
# Store temperature
temperature = 30  # Store current temperature in a variable

# Check temperature
if temperature > 25:  # if temperature is greater than 25
    print("It's hot outside! 🥵")  # do this if True
else:  # if temperature is NOT greater than 25
    print("It's cool outside! 😎")  # do this if False
    
    
# 🔢 STEP 3 — Multiple Conditions (ELIF)
temperature = 15

if temperature > 25:         # If temp > 25
    print("It's hot outside! 🥵")
elif temperature > 15:       # Else if temp > 15
    print("Nice weather! 🙂")
else:                        # Else
    print("It's cold! 🥶")


# 🧪 3rd Real Example
user_input = "hello"

if user_input == "hello":          # If user says hello
    print("Hi there! How can I help you? 🤖")
elif user_input == "bye":          # If user says bye
    print("Goodbye! See you soon! 👋")
else:                              # Any other input
    print("I didn't understand that 😕")
