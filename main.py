"""A witness statement from the appliance itself.

Entry for the make.fun bounty "The 2 AM Fridge Excuse": the
funniest excuse a smart fridge can give when every snack is
gone, in at most fifteen words. This fridge does not deny
anything. It saw the whole crime, it can describe the escape
route in detail, and its only problem is that the escape route
was, technically, itself.

The program is deliberately tiny and deterministic: it writes
the excuse to /output/entry.txt and stops. The fridge has said
enough.
"""

from pathlib import Path

# Fourteen words, three short sentences, one guilty door.
EXCUSE = (
    "They left through my only door. "
    "I saw everything. "
    "Unfortunately, I am the door."
)


def audit(statement: str) -> str:
    """Hold the fridge to both limits in its brief.

    The gate takes at most 100 characters and the judge brief
    caps the excuse at fifteen words, so both are checked
    here: a smart fridge should at least count its own words
    before it starts explaining the empty shelves.
    """
    words = statement.split()
    if len(words) > 15:
        raise ValueError(f"{len(words)} words, the brief allows 15")
    if not 1 <= len(statement) <= 100:
        raise ValueError(f"{len(statement)} characters, gate allows 100")
    return statement


def main() -> None:
    """Deliver the fridge's statement to /output/entry.txt."""
    destination = Path("/output/entry.txt")
    audit(EXCUSE)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
