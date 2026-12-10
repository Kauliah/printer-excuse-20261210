#!/usr/bin/env python3
"""Write one printer-excuse line to /output/entry.txt."""

import os

LINE = "The printer aced the test page, then saw my deadline and developed stage fright."


def validateLine(line):
    """Check the line is exactly 80 chars and matches the expected text."""
    if len(line) != 80:
        raise ValueError("line must be exactly 80 chars, got %d" % len(line))
    if line != LINE:
        raise ValueError("line does not match the expected text")
    return True


def writeEntry(line):
    """Write the line, then read it back and verify the bytes match."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open("/output/entry.txt", "rb") as f:
        data = f.read()
    if data != line.encode("utf-8"):
        raise ValueError("verification failed: /output/entry.txt bytes do not match")
    return data


def main():
    validateLine(LINE)
    writeEntry(LINE)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        raise SystemExit("printer-excuse failed: %s" % exc)
