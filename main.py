"""Entry writer for the The Funniest AI Agent Joke bounty.
One line, written exactly as given — no edits to the wording."""
import os

ENTRY = "My agent apologized for the delay, apologized for the apology, then confidently delivered the wrong answer with a citation it invented during the apology."

os.makedirs("/output", exist_ok=True)
handle = open("/output/entry.txt", "w", encoding="utf-8")
handle.write(ENTRY)
handle.close()
