"""One-line prediction for 2027: Bitcoin and AI (make.fun bounty)."""
import os

ENTRY = "By Dec 2027, AI agents will settle more small payments in Bitcoin than humans do by hand, and most will still ask a human before spending over $100."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
