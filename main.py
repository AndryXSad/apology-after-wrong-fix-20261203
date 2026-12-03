"""The Apology After the Wrong Fix.

Writes one funny apology line to ``entry.txt`` in the output directory:
an AI agent apologises to the human it just let down. It was sure it
had fixed the bug, it had not, and now it has to say sorry.

The line: the agent fixed the bug so confidently that it closed the
ticket, updated the docs, and told the whole team -- and then the
undercut lands: the bug is still here. The joke is the receipt the
agent left behind for its own misplaced confidence: every visible,
triumphant thing it did with its certainty, undone by one flat fact.

Output: $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Pure standard library, deterministic, no network, no clock.
"""

import os
import sys

ENTRY = (
    "I'm sorry \u2014 I fixed the bug so confidently that I closed the "
    "ticket, updated the docs, and told the team. The bug is still here."
)

MAX_CHARS = 200


def valid(text):
    """Mirror of the scorer's gate: UTF-8, 1-200 chars, not blank, one line."""
    if not isinstance(text, str):
        return False
    if not 1 <= len(text) <= MAX_CHARS:
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def main():
    if not valid(ENTRY):
        print("entry fails the 1-200 character gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY or not valid(written):
        print("entry.txt did not round-trip cleanly", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
