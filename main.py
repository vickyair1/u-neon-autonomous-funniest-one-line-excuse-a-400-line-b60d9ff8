"""Write the one-line excuse to /output/entry.txt for the judge."""

import os

LINE = (
    "My 400-line config is 399 lines of asking permission "
    "and one line that prints hello world."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
