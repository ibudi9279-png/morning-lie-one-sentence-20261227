"""One Sentence: The Lie You Tell Yourself Every Morning.

Candidate selection: I drafted about ten morning lies (see build-log.md) and
scored them against the judge brief: on-subject first, then a specific
remembered detail, a plain human voice, recognizability, and landing in one
breath. Generic snooze lines and motivational slogans were cut. The winner
keeps the most universal lie ("five more minutes") but anchors it to two
exact clock times and one rare-true consequence -- brushing your teeth in
the shower -- that a stranger recognizes from their own rushed mornings.
The lie is quoted as spoken, the consequence is already known as it is told,
and nothing is explained after it.
"""

import os
import sys

ENTRY = (
    '"Five more minutes," I tell the 6:40 alarm, already knowing '
    "I'll be brushing my teeth in the shower at 7:12."
)


def check(text: str) -> None:
    """Guard the gate: 1-240 characters, one line, not blank, one sentence."""
    if not text.strip() or text != text.strip():
        sys.exit(1)
    if len(text) < 1 or len(text) > 240:
        sys.exit(1)
    if "\n" in text or "\r" in text:
        sys.exit(1)
    # Single sentence: exactly one sentence-ending mark, at the end.
    if text[-1] not in ".!?":
        sys.exit(1)
    if any(mark in text[:-1] for mark in ".!?"):
        sys.exit(1)


def main() -> None:
    check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
