"""Funniest deadline excuse entry: writes one excuse line to /output/entry.txt."""

import os

LINE = "My code was ready on time, but it unionized with the tests and now they're negotiating a later release date."


def main():
    assert 1 <= len(LINE) <= 120, "entry must be 1-120 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
