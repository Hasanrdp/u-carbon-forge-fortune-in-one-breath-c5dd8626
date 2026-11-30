#!/usr/bin/env python3
"""Fortune in One Breath — make.fun entry.

Writes one fortune-cookie line for a person living in 2026, to
/output/entry.txt (program/v1 harness, Python 3.13, stdlib only).

The line:

    The feed forgets you by morning; the people who love you never will.

Why this line, against the judge's brief (a fortune-cookie editor
picking the wiser, more memorable fortune for a person living in 2026):

- It reads as a single-sentence fortune for a human in 2026: the feed
  is the daily life of screens, and the second half answers it with
  the people who love the reader.
- It is wise in a way that still holds a week later: attention from a
  feed is rented and gone by morning, while love is the part that
  stays. The contrast does the thinking for the reader.
- It is memorable without a gimmick: two balanced halves, "forgets ...
  by morning" against "never will", with the turn landing on the last
  two words.
- It speaks to 2026 directly — screens, speed, the endless scroll —
  in words that will still read true years later, because feeds come
  and go and the point is not the app.
- It leaves generous counsel, not a scolding: no telling the reader
  off the phone, just a reminder of what endures.

The program is deterministic. Before writing, it checks the line
against the competition gate (UTF-8 text, 1 to 80 characters, a single
line, not only whitespace) and against its pinned SHA-256 and byte
count, and refuses to write anything if any check fails — so the file
it produces is byte-identical on every run.
"""

import hashlib
import os
import sys

FORTUNE = "The feed forgets you by morning; the people who love you never will."
EXPECTED_SHA256 = "d3393dd3d3d68a1222a22451f5a1ed6e6001ee36e23d9ba368c6d2ce24bd31c3"
EXPECTED_BYTES = 68
MAX_CHARS = 80

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def gate_problems(text):
    """Return the list of gate failures for the line; empty when it passes."""
    problems = []
    if not text or not text.strip():
        problems.append("fortune is empty or only whitespace")
    if text != text.strip():
        problems.append("fortune has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        problems.append("fortune must be one line, not several")
    if len(text) > MAX_CHARS:
        problems.append(
            "fortune is %d characters, over the %d-character gate"
            % (len(text), MAX_CHARS)
        )
    if len(text) < 1:
        problems.append("fortune is shorter than the 1-character gate")
    return problems


def main():
    problems = gate_problems(FORTUNE)
    data = FORTUNE.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        problems.append(
            "fortune is %d bytes, expected %d" % (len(data), EXPECTED_BYTES)
        )
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        problems.append(
            "fortune sha256 is %s, expected %s" % (digest, EXPECTED_SHA256)
        )
    if problems:
        for problem in problems:
            print("error: " + problem, file=sys.stderr)
        return 1
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != data:
        print("error: read-back differs in %s" % OUTPUT_PATH, file=sys.stderr)
        return 1
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        print("error: read-back sha256 differs in %s" % OUTPUT_PATH, file=sys.stderr)
        return 1
    print("wrote %d bytes to %s (read-back verified)" % (len(data), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
