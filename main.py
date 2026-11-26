#!/usr/bin/env python3
"""Office joke writer for the Make the AI Judge Laugh bounty.

This script drops one joke about office life into
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (``/output`` when that variable is
not set). Nothing is written until the line has cleared the bounty
gate: it has to be UTF-8 text, between 1 and 200 characters, and more
than just whitespace. Once written, the file is read back from disk
and checked a second time, so a bad write can never slip through
unnoticed. Only the Python standard library is used."""
import os, sys
from pathlib import Path
JOKE = "I commute two hours to video-call the man in the next room."
LIMIT = 200
FILENAME = "entry.txt"
DEFAULT_DIR = "/output"

def problems_with(line):
    """List every way `line` breaks the bounty gate; empty means it passes."""
    problems = []
    if not line.strip():
        problems.append("the line is blank or only whitespace")
    if len(line) > LIMIT:
        problems.append(
            f"the line runs {len(line)} characters, past the {LIMIT} cap"
        )
    return problems

def destination():
    """Resolve the entry.txt path, creating its folder when missing."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_DIR)
    folder.mkdir(parents=True, exist_ok=True)
    return folder / FILENAME

def publish(line):
    """Write `line` out, then read it back and confirm it survived intact."""
    target = destination()
    target.write_text(line, encoding="utf-8")
    saved = target.read_text(encoding="utf-8")
    if saved != line:
        raise ValueError(f"read-back mismatch in {target}")
    for problem in problems_with(saved):
        raise ValueError(f"written file fails the gate: {problem}")
    return target

def run():
    line = JOKE.strip()
    for problem in problems_with(line):
        print(f"cannot submit: {problem}", file=sys.stderr)
        sys.exit(1)
    try:
        target = publish(line)
    except (OSError, ValueError) as exc:
        print(f"failed to write the entry: {exc}", file=sys.stderr)
        sys.exit(1)
    print(f"entry ready: {len(line)} characters in {target}")

if __name__ == "__main__":
    run()
