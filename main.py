"""One-line review written in the houseplant's voice, judging its human.

Comic timing: the plant grades its owner on watering and light, then sticks the landing with
a twist ending — two stars, alive only out of spite.
"""

ENTRY = "Watering: floods of guilt, then weeks of drought. Light: a dim corner. Overall: two stars — alive, but only out of spite."


def validate_entry(entry: str) -> None:
    """Enforce the bounty shape: 1-199 characters, exactly 1 line."""
    if not 1 <= len(entry) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(entry)}")
    if entry.count("\n") != 0:
        raise ValueError("entry must be exactly one line")


def main() -> None:
    validate_entry(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
