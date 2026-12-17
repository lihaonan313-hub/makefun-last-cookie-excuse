"""Write the one-line excuse for eating the last Christmas cookie."""

import os

LINE = (
    "I ate the last Christmas cookie to save it from going stale; "
    "it died a hero, and I am its memorial."
)


def excuse() -> str:
    """Return the entry line."""
    return LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(excuse() + "\n")
    print(excuse())


if __name__ == "__main__":
    main()
