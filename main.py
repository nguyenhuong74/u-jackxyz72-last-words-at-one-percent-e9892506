#!/usr/bin/env python3
"""Write the dying battery's single line to /output/entry.txt."""

from pathlib import Path

LINE = (
    "You left my charger at home, cranked me to max brightness at 2%, "
    "so enjoy your boarding pass becoming an expensive mirror."
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry must contain between 1 and 200 characters")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not LINE.strip():
        raise ValueError("entry must not be only whitespace")
    if LINE != LINE.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    LINE.encode("utf-8")  # Fail before writing if it cannot be encoded.

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
