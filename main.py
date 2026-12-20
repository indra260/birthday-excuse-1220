"""Write the birthday excuse to /output/entry.txt.

The line is a fixed string, so every run is byte-identical. It
admits remembering — three times, each time phoneless — and lets
the deadpan final clause carry the grievance: statistically
personal.
"""

import os

LINE = (
    "I remembered your birthday three times yesterday, each time "
    "in a place where my phone wasn't, which feels statistically "
    "personal."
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
