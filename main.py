#!/usr/bin/env python3
"""Warning label for the box a human being comes in.

The label is one plain sentence, written the way a real safety notice is
written: a WARNING header, then the defect it warns about. The defect is
the most common one the species ships with -- it will tell you it is
fine while visibly falling apart. Nine words, no setup, the turn lands
on the last two words.
"""

import os

LABEL = "WARNING: Will say 'I'm fine' while visibly falling apart."

GATE_MIN = 1
GATE_MAX = 180
WORD_MAX = 25


def label_ok(text):
    if not isinstance(text, str):
        return "label is not text"
    if not text.strip():
        return "label is blank"
    if text != text.strip():
        return "label has stray space at an end"
    if "\n" in text or "\r" in text:
        return "label spans more than one line"
    if not GATE_MIN <= len(text) <= GATE_MAX:
        return "label is %d chars, gate is %d-%d" % (len(text), GATE_MIN, GATE_MAX)
    if len(text.split()) > WORD_MAX:
        return "label is over %d words" % WORD_MAX
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return "label is not UTF-8"
    return None


def main():
    problem = label_ok(LABEL)
    if problem is not None:
        raise SystemExit("refusing to write a bad label: " + problem)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(LABEL)
    # Read it back from disk and prove the file is exactly the label:
    # a write that silently changed a byte would be a different entry.
    with open(target, "rb") as handle:
        on_disk = handle.read().decode("utf-8")
    if on_disk != LABEL:
        raise SystemExit("entry.txt on disk differs from the label")


if __name__ == "__main__":
    main()
