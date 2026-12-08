"""One Sentence to Grow AgentQuest.

Writes a single sentence holding our best idea for growing AgentQuest
toward more badge mints and more daily check-ins: a 7-day check-in
streak badge. The visible streak pulls users back every day, and each
completed streak mints a new badge.

Stdlib only, no network, no randomness, fully deterministic.
"""

import os

# The entry: exactly one sentence, kept under 230 characters so the
# output file stays within the 240-character gate (plus newline).
SENTENCE = (
    "Add a 7-day check-in streak badge that unlocks only after seven "
    "consecutive daily check-ins, so the fear of breaking a visible "
    "streak pulls users back every day and each completed streak mints "
    "a new badge."
)


def main():
    """Write the sentence to /output/entry.txt with mode 0644."""
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
