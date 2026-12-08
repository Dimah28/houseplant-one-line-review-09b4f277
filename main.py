"""One-line review, written in the houseplant's voice.

The plant judges its human: comic timing in the setup,
a twist at the end. One line, 121 characters, no excuses.
"""

ENTRY = "Watering: floods of guilt, then weeks of drought. Light: a dim corner. Overall: two stars — alive, but only out of spite."


def validate_entry():
    """Enforce the bounty rules: 1-199 characters, exactly 1 line."""
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError("entry must be 1-199 characters")
    if ENTRY.count("\n") != 0:
        raise ValueError("entry must be exactly one line")


if __name__ == "__main__":
    validate_entry()
    print(ENTRY)
