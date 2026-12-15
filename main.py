#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday (v2).

Writes the entry line to the make.fun output directory. Selected from a
32-candidate pool against the published brief in order: on-subject,
humor, originality, recognisability, concision. DNA: concrete scene,
two people (lead + dev), named detail (5:01), second beat (by Sunday),
closing reversal (the tiny fix gets a war room and catered lunch).
"""

import os

LINE = (
    'My lead said "one-line fix" Friday at 5:01; by Sunday that line '
    "had its own war room and a catered lunch."
)


ENTRY_FILENAME = "entry.txt"
MAX_CHARS = 140


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, ENTRY_FILENAME)


def write_line(path):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, "entry line must fit the 140-char gate"
    path = output_path()
    write_line(path)
    try:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        if os.path.abspath(local) != os.path.abspath(path):
            with open(local, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
