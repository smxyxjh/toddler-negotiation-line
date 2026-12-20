"""A toddler's bedtime negotiation, stated as a firm decision.

The comedy is in the structure: an emphatic promise to go to bed
right now, immediately qualified by a growing list of conditions
that would delay bedtime for most of the evening. This module
keeps that sentence as a single constant and checks its shape
before printing, so the capitalised insistence, the escalating
list, and the giraffe all survive any later tidy-up.
"""

ENTRY = (
    "I AM going to bed right now, right after one more story, "
    "two songs, and a tiny parade for my giraffe."
)
MIN_WORDS = 16
MAX_WORDS = 28
MAX_CHARS = 140
REQUIRED_PHRASES = ("I AM", "right now", "one more story", "giraffe")
ESCALATION = ("one more story", "two songs", "tiny parade")


def word_count(text: str) -> int:
    """Return how many whitespace-separated words ``text`` contains."""
    return len(text.split())


def validate_single_line(text: str) -> list[str]:
    """Collect problems that would stop the entry being one line."""
    errors: list[str] = []
    if not text.strip():
        errors.append("entry must not be empty")
    if "\n" in text or "\r" in text:
        errors.append("entry must stay on a single line")
    if text != text.strip():
        errors.append("entry must not have surrounding whitespace")
    if "  " in text:
        errors.append("entry must not contain double spaces")
    return errors


def validate_entry(text: str) -> list[str]:
    """Check length, word count, punctuation, and the escalation."""
    errors = validate_single_line(text)
    count = word_count(text)
    if not MIN_WORDS <= count <= MAX_WORDS:
        errors.append(f"word count {count} outside {MIN_WORDS}-{MAX_WORDS}")
    if len(text) > MAX_CHARS:
        errors.append(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if not text.endswith(".") or text.count(".") != 1:
        errors.append("entry must be one sentence ending in a full stop")
    for phrase in REQUIRED_PHRASES:
        if phrase not in text:
            errors.append(f"missing required phrase: {phrase!r}")
    positions = [text.find(item) for item in ESCALATION]
    if -1 in positions or positions != sorted(positions):
        errors.append("all bedtime conditions must appear, escalating in order")
    return errors


def main() -> None:
    """Validate the bedtime promise, then print it exactly once."""
    errors = validate_entry(ENTRY)
    if errors:
        raise ValueError("; ".join(errors))
    print(ENTRY)


if __name__ == "__main__":
    main()
