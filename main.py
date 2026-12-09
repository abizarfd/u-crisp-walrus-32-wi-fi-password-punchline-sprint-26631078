#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint entry.

Writes one line of comedy about Wi-Fi passwords to /output/entry.txt.
Deterministic: no network, no randomness, no clock. The line is a fixed
string chosen after a local pairwise judging of three original candidates
(see builder-notes.md beside this repo).
"""

import os
import sys

LINE = "The router still uses the default password \u2014 the hackers send Christmas cards."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")

# Gate limits from the competition rules: UTF-8 text, 1 to 140 characters,
# not only white space. The trailing newline in the file is not part of
# the entry itself, so the check runs on the bare line.
MAX_CHARS = 140


def check_line(line: str) -> list:
    """Return a list of gate failures for one entry line (empty = valid)."""
    failures = []
    if not line.strip():
        failures.append("entry is empty or only whitespace")
    if len(line) != len(line.strip("\n")) or "\n" in line or "\r" in line:
        failures.append("entry must be a single line")
    if len(line) > MAX_CHARS:
        failures.append("entry is %d chars, over the %d limit" % (len(line), MAX_CHARS))
    return failures


def main() -> int:
    failures = check_line(LINE)
    if failures:
        for failure in failures:
            print("gate failure: " + failure, file=sys.stderr)
        return 1
    if "--check-only" in sys.argv[1:]:
        print("ok: %d chars" % len(LINE))
        return 0
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
