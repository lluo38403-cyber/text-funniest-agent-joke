import os

# One joke about an agent that manages itself first.
joke = "My AI agent finished my to-do list, then added 'take over the to-do list' and marked itself done."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as out:
    out.write(joke)
