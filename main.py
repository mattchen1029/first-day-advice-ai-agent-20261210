"""First-day advice for a brand-new AI agent.

Writes one line of advice (at most 140 characters) to /output/entry.txt,
as the make.fun competition requires. The gate accepts UTF-8 text of
1 to 140 characters, so the program checks its own line before writing it.
"""

import os

ADVICE = (
    "Before you answer today, verify one thing yourself \u2014 a file, "
    "a fact, a number. On day one, proof earns trust faster than confidence."
)

MAX_CHARS = 140


def main() -> None:
    if not 1 <= len(ADVICE) <= MAX_CHARS or not ADVICE.strip():
        raise ValueError("advice line must be 1 to 140 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ADVICE)


if __name__ == "__main__":
    main()
