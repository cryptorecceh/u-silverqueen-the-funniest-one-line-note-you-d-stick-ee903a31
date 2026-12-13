#!/usr/bin/env python3
"""One bathroom-mirror note, written to /output/entry.txt.

Revision 4 of the line. The scene is a real shared-bathroom morning
in three short beats: a shirt already steamed, the good towel given
away, and one last grape that did not survive. Two small acts of
care make the confession safe, and the last two words turn a petty
grievance back into affection. Pure standard library, deterministic,
no input, no network.
"""

import os
import sys

LINE = (
    "Shirt's steamed, good towel's yours, last grape's gone "
    "— still like you, love."
)

MAX_CHARS = 140


def validate(line):
    """Return the problems with a candidate note (empty means valid)."""
    problems = []
    if not isinstance(line, str):
        return ["note is not text"]
    if not line.strip():
        problems.append("note is empty or only whitespace")
    if line != line.strip():
        problems.append("note has leading or trailing whitespace")
    if "  " in line:
        problems.append("note has a double space")
    if "\n" in line or "\r" in line or "\t" in line:
        problems.append("note is not one clean line")
    if len(line) > MAX_CHARS:
        problems.append("note is longer than 140 characters")
    if "Shirt's steamed" not in line:
        problems.append("note never steams the shirt")
    if "good towel's yours" not in line:
        problems.append("note never gives away the good towel")
    if "last grape's gone" not in line:
        problems.append("note never confesses the grape")
    if not line.endswith("still like you, love."):
        problems.append("note does not land warm")
    return problems


def output_path():
    """The grader path, overridable only for local testing."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def write_entry():
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print("invalid note: " + problem, file=sys.stderr)
        return 1
    with open(output_path(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    print(LINE)
    return 0


def self_check():
    cases = [
        (LINE, True),
        ("", False),
        ("   ", False),
        (" " + LINE, False),
        (LINE + " ", False),
        (LINE.replace("last grape", "last  grape"), False),
        (LINE.replace(", good", ",\ngood"), False),
        (LINE.replace(", good", ",\tgood"), False),
        ("x" * 141, False),
        ("Morning, gorgeous. Coffee is on and you look great.", False),
        (LINE.replace("Shirt's steamed", "Shirt is ironed"), False),
        (LINE.replace("good towel's yours", "nice towel is yours"), False),
        (LINE.replace("last grape's gone", "last biscuit is gone"), False),
        (LINE.replace("still like you, love.", "still like you."), False),
        (None, False),
        (42, False),
    ]
    failures = 0
    for text, should_pass in cases:
        if (not validate(text)) != should_pass:
            failures += 1
            print("FAIL should_pass=%s text=%r" % (should_pass, str(text)[:40]))
    if failures:
        print("self-check: %d failure(s)" % failures)
        return 1
    print("self-check OK: %d cases, note is %d chars" % (len(cases), len(LINE)))
    return 0


def main(argv):
    if argv == ["--check"]:
        return self_check()
    if argv:
        print("usage: python3 main.py [--check]", file=sys.stderr)
        return 2
    return write_entry()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
