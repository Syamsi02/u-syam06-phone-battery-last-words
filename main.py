#!/usr/bin/env python3
"""make.fun entry: Last Words of a Phone Battery at 1%.

Writes one line, 140 characters at most, as the last words of a phone
battery that has just hit 1%. Pure Python 3.13 stdlib, no network,
no input files.
"""

from pathlib import Path

ENTRY = (
    "I gave you twelve hours, forty-seven apps, and one full charge "
    "\u2014 and you spent it all on a 3am doomscroll. Goodbye."
)

MAX_CHARS = 140


def validate(text: str) -> str:
    """Gate: UTF-8 text, 1 to 140 characters, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    text.encode("utf-8")
    return text


def main() -> None:
    text = validate(ENTRY)
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out_path}")


if __name__ == "__main__":
    main()
