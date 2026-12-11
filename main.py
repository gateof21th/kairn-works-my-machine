"""Write the one-line excuse entry to /output/entry.txt."""

from pathlib import Path

LINE = (
    "— because I left FEATURE_CHECKOUT=on only in my .env, kept an admin "
    "cookie, and demoed Tuesday's cached build; at 9:04 a.m. the CEO "
    "clicked Checkout on my screenshare and bought a blank page."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"entry must be 1-200 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be only whitespace"

    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
