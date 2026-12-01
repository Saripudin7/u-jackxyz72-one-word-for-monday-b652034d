#!/usr/bin/env python3
"""One Word for Monday - entry program.

Writes a single word, the proposed replacement name for Monday, to
/output/entry.txt. Standard library only and fully deterministic:
every run writes exactly the same bytes.

The word: Nova. A name in its own right (also a given name), short
and brisk, easy to say and to remember after hearing it once, and it
slides into ordinary sentences wherever "Monday" would go:
"See you on Nova", "Nova morning".
"""

from os import environ
from pathlib import Path

WORD = "Nova"
DEFAULT_OUTPUT_PATH = Path("/output/entry.txt")


def check_word(word: str) -> None:
    """Enforce the competition gate before writing anything.

    The gate accepts UTF-8 text of 1 to 20 characters, not only white
    space, and the task requires a single word with no spaces.
    """
    if not 1 <= len(word) <= 20:
        raise ValueError("word must be 1 to 20 characters long")
    if not word.strip():
        raise ValueError("word must not be only white space")
    if any(ch.isspace() for ch in word):
        raise ValueError("word must be a single word with no spaces")


def resolve_output_path() -> Path:
    """Default /output/entry.txt; MAKEFUN_OUTPUT overrides it for local runs."""
    override = environ.get("MAKEFUN_OUTPUT")
    if override:
        return Path(override)
    return DEFAULT_OUTPUT_PATH


def main() -> int:
    check_word(WORD)
    output_path = resolve_output_path()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(WORD, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
