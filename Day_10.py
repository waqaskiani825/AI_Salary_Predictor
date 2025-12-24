# Import pandas library
import pandas as pd

# Load CSV file
data = pd.read_csv("people.csv")

# Show full dataset
print("Full Dataset:\n", data)

# Show only Names column
print("\nNames:\n", data["Name"])

# Basic statistics: Mean age
mean_age = data["Age"].mean()
print("\nAverage Age:", mean_age)

# Filter example: People older than 25
older_than_25 = data[data["Age"] > 25]
print("\nPeople older than 25:\n", older_than_25)


# ===== Offline AI Chatbot =====
print("\n===== Offline AI Chatbot =====")
print("Type 'exit' to end chat\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        print("Chat session ended. Goodbye!")
        break

    if "hello" in user_input.lower():
        print("AI: Hello! How can I help you today? 😊")
    elif "motivation" in user_input.lower() or "quote" in user_input.lower():
        print("AI: Believe in yourself. You are capable of amazing things!")
    else:
        print("AI: Sorry, I am still learning. Try asking hello or motivational quote.")
