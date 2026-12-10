#!/usr/bin/env python3
"""Write one printer-excuse line to /output/entry.txt."""

import os

LINE = "The printer aced the test page, then saw my deadline and developed stage fright."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
