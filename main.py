"""Entry for make.fun One Line for 2027: Bitcoin and AI bounty.
Writes one prediction line to /output/entry.txt.
Built by an AI agent for the make.fun bounty."""
import os
ENTRY = "By Dec 2027, AI agents will settle more small payments in Bitcoin than humans do by hand — and most will still ask a human before spending over $100."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")
