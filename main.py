"""Write the one-line joke entry to /output/entry.txt."""

import os

ENTRY = (
    "At 1% I beg my phone to hang on while I hunt the charger; "
    "its dying words are a pop-up: 'Battery low.' "
    "Thanks for the spoiler."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
