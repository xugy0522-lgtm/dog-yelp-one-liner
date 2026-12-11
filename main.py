"""Dog's one-line Yelp review of living with its owner.

Writes a single line (at most 199 characters) to /output/entry.txt.
Standard library only.
"""

import os

ENTRY = (
    "3 stars: Chef eats crisps over the sink so they 'don't count,' "
    "then calls me the beggar. Still return nightly for the one crisp "
    "he drops by the bin, pretending not to notice."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
