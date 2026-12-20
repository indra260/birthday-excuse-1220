"""Write the birthday excuse to /output/entry.txt.

The line is a fixed string, so every run is byte-identical: the card
was remembered, bought, written and mailed — just to the old address.
The excuse admits everything except forgetting, and a stranger named
Greg collects the great week that was meant for the birthday.
"""

import os

LINE = (
    "I remembered your birthday, bought a card, wrote in it, and "
    "mailed it to your old address. Somewhere, a stranger named Greg "
    "is having a great week."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
