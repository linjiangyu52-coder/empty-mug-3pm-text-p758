"""Empty Mug, 3 PM: one text, at most 160 characters.

The program writes a single text message, as if an empty coffee mug
on a desk were texting its owner at 3 PM to beg for a refill, to
/output/entry.txt for the make.fun grader.
"""

from pathlib import Path

# One clean joke, told in the mug's own voice: it has sat empty since
# eleven, its owner is complaining about being tired to the one
# object that could fix it, and the refill is framed as mutual rescue.
TEXT = (
    "3 PM. Empty since eleven, and you just told me you're tired. "
    "I can't fix that from inside the problem. "
    "Refill me — we both make it to five."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(TEXT) <= MAX_CHARS, f"text is {len(TEXT)} characters"
    assert TEXT.strip(), "text must not be only whitespace"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
