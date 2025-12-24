# 🧠 Concept (Very Simple)

# for loop → Repeat a known number of times

# while loop → Repeat until a condition is false

# Think like:

# “I want to say hello 5 times” → for loop
# “Keep asking until the user says bye” → while loop

# 🔹 FOR LOOP Example
# Repeat a task 5 times
for i in range(5):  # i goes from 0 to 4
    print(f"Hello AI Engineer! Step {i+1}")  # Print each step


# 🔹 WHILE LOOP Example
# Repeat until condition is false
count = 0                  # Start count at 0

while count < 5:            # Continue as long as count < 5
    print(f"Learning AI Step {count+1}")
    count += 1             # Increase count by 1 each time

user_input = ""

while user_input != "bye":          # Keep asking until user types "bye"
    user_input = input("Say something: ")  # Take input from user
    print(f"You said: {user_input}")
