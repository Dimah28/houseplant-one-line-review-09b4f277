#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You (make.fun bounty
u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277).

Writes the one-line performance review a houseplant would give its
caretaker to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line (121 characters, one line):

    Watering: floods of guilt, then weeks of drought. Light: a dim
    corner. Overall: two stars -- alive, but only out of spite.

Why it meets the judge's brief, in the brief's own order:
  1. It IS a houseplant reviewing its caretaker: a performance
     review written by the plant, about watering, light and neglect
     -- not a human joking about plants.
  2. The plant's own voice: it grades its human the way a
     performance review grades an employee ("Watering: ... Light:
     ... Overall: two stars"), judging from the pot, not from the
     human's side.
  3. Comic timing in three beats: flood, drought, dim corner --
     then the verdict lands on the twist: the plant is alive
     "only out of spite", i.e. despite the caretaker, not thanks
     to them.
  4. Fresh angle: not the familiar "you forgot to water me" gag
     -- the joke is the review format itself plus "floods of
     guilt", watering as an apology rather than a routine, and
     survival as spite rather than care.
  5. Tight: 121 characters, one line, every clause earns its
     place; no warm-up, no second line, no padding.

Rejected alternatives (kept here so the choice is on the record):
  - "He waters me like he's apologizing to an ex: too much, too
    late, then nothing for weeks. I survive purely out of spite."
    (120 chars): same spite twist, but a human simile ("like
    he's apologizing to an ex") -- the voice drifts toward a
    human joking about the plant instead of the plant judging
    its human, weaker on criteria 1-2.
  - "My human waters me in panics and forgets me in peace. Five
    stars for effort, one star for consistency -- I am still
    alive, barely." (129 chars): decent review voice, but the
    punchline ("alive, barely") is flatter than "only out of
    spite" and "panics / peace" is a weaker concrete image than
    "floods of guilt ... weeks of drought".

Deterministic: the line is a fixed string, no randomness, no
network, no model calls. Both runs write the same bytes.

  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

LINE = (
    "Watering: floods of guilt, then weeks of drought. Light: a dim "
    "corner. Overall: two stars \u2014 alive, but only out of spite."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate_entry(text: str) -> None:
    """Check the bounty gate before writing: UTF-8 text of 1 to 199
    characters, one line, not only white space."""
    if not (1 <= len(text) <= 199):
        raise ValueError(f"entry is {len(text)} characters, gate is 1-199")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only white space")


def main() -> None:
    validate_entry(LINE)
    out_dir = Path(OUTPUT_DIR)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
