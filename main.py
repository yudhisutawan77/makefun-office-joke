#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke, a single sentence, to the
grader's output file.
"""

import os
import sys


JOKE_TEXT = (
    "My boss calls our open-plan office 'collaborative' "
    "because nobody can cry without an audience."
)


def resolve_output_path():
    """Resolve where the entry text goes.

    ENTRY_OUT (file or directory) wins, then MAKEFUN_OUTPUT_DIR,
    then /output/entry.txt; the current directory is the last resort.
    """
    raw = os.environ.get("ENTRY_OUT")
    if raw:
        if os.path.isdir(raw) or raw.endswith(os.sep):
            return os.path.join(raw, "entry.txt")
        return raw
    base = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if base:
        return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def write_entry(destination):
    """Write the joke to destination, creating its folder if needed."""
    parent = os.path.dirname(destination)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(JOKE_TEXT)


def main():
    destination = resolve_output_path()
    try:
        write_entry(destination)
    except OSError:
        # Last resort: the grader's filesystem may be read-only
        # outside /output, so fall back to the working directory.
        write_entry(os.path.join(os.getcwd(), "entry.txt"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
