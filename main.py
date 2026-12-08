"""Houseplant one-line review.

A one-line review written in the houseplant's voice judging its human:
comic timing, twist ending. Prints the review to stdout.
"""

ENTRY = "Watering: floods of guilt, then weeks of drought. Light: a dim corner. Overall: two stars — alive, but only out of spite."


def validate_entry():
    """Enforce 1-199 characters and exactly 1 line."""
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError(f"ENTRY must be 1-199 characters, got {len(ENTRY)}")
    if ENTRY.count("\n") != 0:
        raise ValueError("ENTRY must be exactly 1 line")


if __name__ == "__main__":
    validate_entry()
    print(ENTRY)
