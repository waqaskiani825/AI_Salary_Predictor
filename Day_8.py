# 🟢 DAY 8 — CLASSES & OBJECTS
# 🧠 Concept (Simple)

# Class = blueprint / template

# Object = real instance of a class

# Attribute = property (data)

# Method = function inside class

# Think like:

# Class = Car blueprint
# Object = Your Tesla
# Attribute = color, model
# Method = drive(), stop()

# 🔹 STEP 1 — Create a Simple Class

# Define a class for AI Agent

class AIAgent:                 # Define class AIAgent (blueprint)
    def __init__(self, name):  # __init__ runs when object is created
        self.name = name       # Assign name to object (attribute)

    def greet(self):            # Define a method (function inside class)
        print(f"Hello! I am {self.name}, your AI assistant 🤖")

agent1 = AIAgent("Jarvis")     # Create object 'agent1' from class
agent1.greet()                 # Call object's greet method


# 🔹 STEP 3 — Add More Methods
class AIAgent:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print(f"Hello! I am {self.name}, your AI assistant 🤖")

    def perform_task(self, task):   # new method
        print(f"{self.name} is performing: {task}")

# Create object
agent2 = AIAgent("Alexa")
agent2.greet()
agent2.perform_task("Summarizing text")
agent2.perform_task("Answering questions")


# 🔹 STEP 3 — Real AI Example

# AI Chat Agent storing memory
class ChatAgent:
    def __init__(self, name):
        self.name = name
        self.memory = []      # attribute to store conversation

    def talk(self, message):
        self.memory.append(message)   # save message to memory
        print(f"{self.name} heard: {message}")

# Create object
bot = ChatAgent("GPT-Bot")
bot.talk("Hello!")
bot.talk("Can you summarize this article?")
print("Memory:", bot.memory)
