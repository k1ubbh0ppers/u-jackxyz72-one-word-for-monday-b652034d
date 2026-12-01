#!/bin/sh
# verify.sh — local gate check for the "Dawn" entry.
# Runs main.py, then re-checks the written /output/entry.txt (or the
# ./output/entry.txt fallback) against the sealed scorer's gate: UTF-8
# text, 1-20 characters, not only whitespace, one word, no spaces.
# Prints PASS and exits 0 when everything holds, else exits 1.
set -eu
cd "$(dirname "$0")"

python3 main.py

if [ -f /output/entry.txt ]; then
  WRITTEN=/output/entry.txt
else
  WRITTEN=./output/entry.txt
fi

python3 - "$WRITTEN" <<'PY'
import sys

entry_path = sys.argv[1]
raw = open(entry_path, "rb").read()
word = raw.decode("utf-8")  # raises when the file is not UTF-8
if not 1 <= len(word) <= 20:
    sys.exit("length %d is outside the 1-20 gate" % len(word))
if word.strip() == "":
    sys.exit("entry is blank or only whitespace")
if "\n" in word or "\r" in word:
    sys.exit("entry spans more than one line")
if any(letter.isspace() for letter in word):
    sys.exit("entry contains whitespace")
if len(word.split()) != 1:
    sys.exit("entry is not exactly one word")
print("PASS: %s = %r (%d bytes, %d characters, 1 word)"
      % (entry_path, word, len(raw), len(word)))
PY
