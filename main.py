"""One Bowl, Five Minutes: Best High-Protein Snack.

The entry is a single line describing a cold, no-cook bowl that can be
assembled in five minutes from ordinary supermarket ingredients.  The
script validates the line against the bounty gate before writing it to
``entry.txt`` beside this file, so a careless edit cannot silently push
the submission over the character cap or split it across lines.
"""

from pathlib import Path

# The exact submission line.  It names the base, the flavourings, the
# extra protein source, the toppings, the serving temperature, the
# texture and the headline protein figure, all inside one sentence.
BOWL_LINE = (
    "Whisk 200g Greek yogurt with peanut butter, honey and cinnamon; "
    "fold in cottage cheese, top with banana, crushed walnuts and cocoa. "
    "Cold, creamy, 38g protein."
)

# Bounty gate: at most 180 characters on a single line.
CHARACTER_CAP = 180
EXPECTED_LINES = 1

# Ingredients and qualities the line must keep mentioning.  If a future
# edit drops one of these, the bowl stops matching the brief.
REQUIRED_FRAGMENTS = (
    "Greek yogurt",
    "peanut butter",
    "cottage cheese",
    "banana",
    "walnuts",
    "38g protein",
)


def line_count(text: str) -> int:
    """Return how many physical lines the text occupies."""
    if not text:
        return 0
    return text.count("\n") + 1


def check_length(text: str) -> None:
    """Reject an empty line or one that exceeds the character cap."""
    if not text.strip():
        raise ValueError("entry line is empty")
    if len(text) > CHARACTER_CAP:
        raise ValueError(
            f"entry is {len(text)} chars, cap is {CHARACTER_CAP}"
        )


def check_shape(text: str) -> None:
    """Reject multi-line text, stray padding and double spaces."""
    if line_count(text) != EXPECTED_LINES:
        raise ValueError("entry must be exactly one line")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "  " in text:
        raise ValueError("entry contains a double space")


def check_content(text: str) -> None:
    """Make sure every required ingredient fragment is still present."""
    missing = [frag for frag in REQUIRED_FRAGMENTS if frag not in text]
    if missing:
        raise ValueError(f"entry is missing fragments: {missing}")


def validate(text: str) -> str:
    """Run every gate check and return the text unchanged."""
    check_length(text)
    check_shape(text)
    check_content(text)
    return text


def output_path() -> Path:
    """The entry file always lives next to this script."""
    return Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    line = validate(BOWL_LINE)
    target = output_path()
    target.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"wrote {target} ({len(line)}/{CHARACTER_CAP} chars, 1 line)")


if __name__ == "__main__":
    main()
