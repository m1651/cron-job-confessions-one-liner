"""Cron Job Confessions: write one 140-character excuse to /output/entry.txt."""

import os

ENTRY = (
    "I saw * * * * * and read five stars, so your monthly job got "
    "what five-star jobs get: 1,440 encores a day."
)


def main() -> None:
    # Fail loudly rather than write an entry the gate would refuse:
    # 1-140 characters, not only whitespace, exactly one line.
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip() or "\n" in ENTRY:
        raise ValueError(f"entry must be one line of 1-140 chars: {len(ENTRY)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
