"""The Friday Afternoon Alibi -- emit the one-line entry.

Rebuilt from scratch: the log line is pieced together from clauses
joined with single spaces, with the em dash supplied as a code point.
Standard library only, Python 3.13, fully deterministic.
"""

import os


def assemble_log() -> str:
    dash = "\u2014"
    clauses = [
        "Log, Friday 4:47 PM:",
        "I deleted the production database.",
        "The backup is intact",
        dash,
        "it is also from Friday.",
        "Fix scheduled for Monday, obviously.",
    ]
    return " ".join(clauses)


def run() -> None:
    destination_dir = os.getenv("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(destination_dir, exist_ok=True)
    line = assemble_log()
    size = len(line)
    if size < 1 or size > 160:
        raise ValueError("entry must be 1-160 characters, got %d" % size)
    with open(os.path.join(destination_dir, "entry.txt"), "w", encoding="utf-8") as out:
        out.write(line)


if __name__ == "__main__":
    run()
