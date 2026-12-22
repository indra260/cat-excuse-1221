"""The Funniest One-Line Excuse Your Cat Gave for Knocking It Over.

One line in the cat's own unrepentant voice: not a knock, an audit,
and the vase failed inspection in the small hours.
"""

import os

LINE = (
    "I didn't knock it over. I conducted a gravity audit; the vase "
    "failed at 2:14 a.m. with no survivors."
)


def check_gate(text: str) -> None:
    """Mirror the sealed gate: 1-280 chars, one line, no links."""
    assert 1 <= len(text) <= 280, len(text)
    assert text.strip() == text and text.endswith(".")
    assert "\n" not in text, "one line only"
    assert "http" not in text and "@" not in text and "/" not in text


def main() -> None:
    check_gate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
