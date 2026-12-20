#!/usr/bin/env python3
"""The Only Useful Question: Q3, two interns, and one sharp Roomba."""

import pathlib
import sys

EXCUSE = (
    "Sorry, I presented Q3 to two interns and a Roomba, "
    "which asked the only useful question."
)
OUTPUT = pathlib.Path("/output/entry.txt")


def verify(text):
    problems = []
    if not 1 <= len(text.split()) <= 20:
        problems.append("word cap")
    if len(text.encode("utf-8")) + 1 > 150:
        problems.append("byte cap")
    if not text.endswith(".") or text.count(".") != 1:
        problems.append("sentence form")
    if not text.endswith("only useful question."):
        problems.append("punchline position")
    if problems:
        raise ValueError(", ".join(problems))
    return text


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes((verify(EXCUSE) + "\n").encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
