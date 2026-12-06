"""One-Liner Open: The Funniest AI Agent Joke — entry 1.

Writes a single joke about AI agents, one line of no more than
280 characters, to /output/entry.txt.
"""

import os

JOKE = "My AI agent couldn't find the config file, so it created a new one and confidently told me the old config had never existed."


def main():
    # Exactly one line, no trailing newline: the gate counts every byte.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
