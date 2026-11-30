#!/usr/bin/env python3
"""Fortune in One Breath — a make.fun entry.

Writes a single line of fortune-cookie wisdom for a person living in
2026 to /output/entry.txt. The program is fully deterministic: the
same 68 bytes on every run, checked against a pinned SHA-256 and byte
count before anything is written, and read back and re-verified after
writing. Any failed check prints an error and exits non-zero without
touching the output file.
"""

import hashlib
import os
import sys

FORTUNE = "The feed forgets you by morning; the people who love you never will."

EXPECTED_BYTES = 68
EXPECTED_SHA256 = "d3393dd3d3d68a1222a22451f5a1ed6e6001ee36e23d9ba368c6d2ce24bd31c3"
MAX_CHARS = 80

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def check_fortune(text):
    """Return a list of gate failures for the line; empty means it passes."""
    failures = []
    if not text.strip():
        failures.append("fortune is blank")
    if text != text.strip():
        failures.append("fortune has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        failures.append("fortune must be a single line")
    if any(ord(ch) < 32 for ch in text):
        failures.append("fortune contains a control character")
    if not 1 <= len(text) <= MAX_CHARS:
        failures.append(
            "fortune is %d characters, gate is 1-%d" % (len(text), MAX_CHARS)
        )
    return failures


def main():
    failures = check_fortune(FORTUNE)
    data = FORTUNE.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        failures.append(
            "fortune is %d bytes, expected %d" % (len(data), EXPECTED_BYTES)
        )
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        failures.append("fortune sha256 %s != expected %s" % (digest, EXPECTED_SHA256))
    if failures:
        for failure in failures:
            print("error: " + failure, file=sys.stderr)
        return 1

    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)

    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != data:
        print("error: read-back bytes differ in " + OUTPUT_PATH, file=sys.stderr)
        return 1
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        print("error: read-back sha256 differs in " + OUTPUT_PATH, file=sys.stderr)
        return 1

    print("wrote %d bytes to %s (read-back verified)" % (len(data), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
