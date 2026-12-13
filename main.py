#!/usr/bin/env python3
"""Emit the neglected houseplant's single-line note."""

import os

LINE = (
    "No rush at all — my soil has gone quite crisp, "
    "but I do so enjoy watching you water the plastic one."
)


def destination():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(folder, "entry.txt")


def check(line):
    """Refuse anything the gate would refuse, before touching disk."""
    if line != line.strip() or not line:
        raise SystemExit("note must be non-blank with clean edges")
    if "\n" in line or "\r" in line:
        raise SystemExit("note must stay on one line")
    if len(line) > 200:
        raise SystemExit("note exceeds the 200-character gate")
    return line


def run():
    line = check(LINE)
    target = destination()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    payload = (line + "\n").encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(payload)
    with open(target, "rb") as handle:
        if handle.read() != payload:
            raise SystemExit("entry.txt read-back did not match the note")


if __name__ == "__main__":
    run()
