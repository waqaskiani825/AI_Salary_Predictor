# 🟢 DAY 5 — LISTS IN PYTHON
# 🧠 Concept (Simple)

# A list is like a row of boxes

# Each box can store a value

# You can access, add, remove, or change values

# Think like:

# “I want to store my top 5 AI tools” → use a list


#🔹 STEP 1 — Access Items in a List

# Store top 5 AI tools
ai_tools = ["ChatGPT", "Claude", "Gemini", "LangChain", "LlamaIndex"]

# Print the list
print(ai_tools)

# 🔹 STEP 2 — Access Items in a List

# Print first AI tool
print(ai_tools[0])  # Lists start at 0
# Print last AI tool
print(ai_tools[4])  # Or -1 for last item
print(ai_tools[-4])

# 🔹 STEP 3 — Add / Remove Items

# Add a new tool
ai_tools.append("Bard")  
print(ai_tools)

# Remove a tool
ai_tools.remove("Claude")  
print(ai_tools)

#🔹 STEP 4 — Loop Through a List

# Print each tool
for tool in ai_tools:  
    print(f"AI Tool: {tool}")

#🔹 STEP 5 — Real AI Example
# List of tasks for AI Agent
tasks = ["Summarize text", "Answer questions", "Translate", "Generate code"]

# Ask agent to complete tasks
for task in tasks:
    print(f"AI Agent is performing: {task} 🤖")
