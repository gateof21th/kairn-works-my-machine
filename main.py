"""Write the one-line excuse entry to /output/entry.txt.

Competition: "It Works on My Machine: One Line Excuse".
The entry is a single line of at most 200 characters. It opens mid-sentence
with an em dash, as if answering "why did it only work on your machine?",
then confesses the three things that differed locally before landing on the
moment the CEO clicked Checkout and bought a blank page.
"""

from pathlib import Path

# The entry itself. Kept as one literal so the exact submitted text is
# visible at a glance, with no assembly or formatting surprises.
LINE = "— because FEATURE_CHECKOUT=on lived only in my .env, beside an admin cookie and Tuesday's cached build; at 9:04 a.m. the CEO clicked Checkout on my screenshare and bought a blank page."

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200


def validate(line: str) -> None:
    """Enforce the competition rules before anything is written."""
    assert line.strip(), "entry must not be empty or only whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert "\t" not in line, "entry must not contain tabs"
    assert "  " not in line, "entry must not contain double spaces"
    assert line == line.strip(), "entry must not have surrounding whitespace"
    assert len(line) <= MAX_CHARS, (
        f"entry must be at most {MAX_CHARS} chars, got {len(line)}"
    )


def self_check(line: str) -> None:
    """Guard the concrete details that carry the joke.

    The line works because it confesses exact local-only conditions and a
    specific witnessed failure, not a generic "it broke in production".
    If a future edit drops one of those beats, fail loudly instead of
    silently submitting a blander excuse.
    """
    assert line.startswith("— because "), "entry must open as a confession"
    for beat in (
        "FEATURE_CHECKOUT=on",
        "my .env",
        "admin cookie",
        "Tuesday's cached build",
        "9:04 a.m.",
        "CEO",
        "clicked Checkout",
        "screenshare",
        "bought a blank page.",
    ):
        assert beat in line, f"entry lost a key detail: {beat!r}"


def main() -> None:
    validate(LINE)
    self_check(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    # Round-trip check: the file must contain exactly the one line,
    # with no trailing newline or encoding drift.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == LINE, "written entry does not match the source line"


if __name__ == "__main__":
    main()
