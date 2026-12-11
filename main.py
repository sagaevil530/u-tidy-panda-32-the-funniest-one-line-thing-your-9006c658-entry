"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes the entry line to /output/entry.txt.
"""

import os

LINE = "I'm not dying. I'm finally closing all 83 tabs. Permanently."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
