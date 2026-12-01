#!/usr/bin/env python3
"""Monday, renamed: a one-word replacement, ready for make.fun.

This entry proposes a single word to take Monday's place on the
calendar. The chosen word is Dawn — a real word, also a common given
name, so it lands as a name instead of a description or a joke that
needs explaining. One syllable, four letters, easy to say once and
remember afterwards. It means the first light of the day, which suits
the first day of the working week: brisk and fresh rather than gloomy.
And it drops into any sentence where Monday used to sit — "See you
on Dawn", "next Dawn", "Dawn morning".

The program is fully deterministic. It touches no network, reads no
files and rolls no dice: it checks the candidate against the sealed
scorer's gate, then writes it to /output/entry.txt.
"""

import os
import sys

# The candidate word, exactly as it will be judged.
CANDIDATE = "Dawn"

# Gate limits from the bounty rules: 1 to 20 characters of UTF-8 text.
LOWER = 1
UPPER = 20

# Where the sealed scorer looks for the entry.
TARGET = "/output/entry.txt"
SPARE = "./output/entry.txt"


def fail(reason):
    """Abort with a plain-language reason for the failure."""
    sys.exit("entry rejected: " + reason)


def validate_candidate(word):
    """Run the gate checks in order: line, blankness, length, spaces."""
    if "\n" in word or "\r" in word:
        fail("the word must sit on one line only")
    if word.strip() == "":
        fail("the word must not be blank or only spaces")
    if not LOWER <= len(word) <= UPPER:
        fail(
            "the word is %d characters long, but the gate allows %d-%d"
            % (len(word), LOWER, UPPER)
        )
    if any(symbol.isspace() for symbol in word):
        fail("the word must not contain any whitespace at all")
    if len(word.split()) != 1:
        fail("the entry must be exactly one word, nothing more")


def report(word):
    """A short summary line for the log, so a run can be eyeballed."""
    return "%d characters, one word: %s" % (len(word), word)


def store(word):
    """Write the word with no trailing newline; fall back to ./output.

    After writing, read the file back and compare it byte for byte, so
    a half-written entry never slips through unnoticed.
    """
    for place in (TARGET, SPARE):
        try:
            folder = os.path.dirname(place)
            os.makedirs(folder, exist_ok=True)
            with open(place, "w", encoding="utf-8", newline="") as handle:
                handle.write(word)
            with open(place, "r", encoding="utf-8", newline="") as handle:
                if handle.read() != word:
                    continue
            return
        except OSError:
            continue
    fail("could not write the entry anywhere")


def run():
    choice = CANDIDATE.strip()
    validate_candidate(choice)
    print(report(choice))
    store(choice)


if __name__ == "__main__":
    run()
