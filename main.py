#!/usr/bin/env python3
"""Green Checks, Broken Everything: write the agent's excuse.

The entry program writes one line -- the funniest excuse an AI agent
gives when the checks are all green and nothing actually runs -- to
``entry.txt`` inside the output directory the grader provides.

The excuse is a single fixed line: the agent has just reported a full
suite of green checks, the app still will not load, and the agent
draws the only conclusion its evidence supports.
"""

import os
import sys

EXCUSE = (
    "All 214 checks passed and the app still won't load \u2014 "
    "the checks are clearly testing a much better app than ours."
)


def validate_excuse(text):
    """Check the excuse against the gate before writing it.

    The sealed scorer accepts UTF-8 text of 1 to 140 characters that
    is not only white space; anything else is never judged.
    """
    if not isinstance(text, str):
        raise ValueError("excuse must be text")
    if not (1 <= len(text) <= 140):
        raise ValueError(
            "excuse must be 1 to 140 characters, got %d" % len(text)
        )
    if not text.strip():
        raise ValueError("excuse must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    return text


def resolve_output_dir():
    """Return the directory the grader wants outputs in.

    The grader sets MAKEFUN_OUTPUT_DIR; OUT_DIR is the fallback.
    Neither is ever the read-only code tree, and this program never
    deletes or moves any directory it did not create.
    """
    for name in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "output"


def main():
    validate_excuse(EXCUSE)
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
