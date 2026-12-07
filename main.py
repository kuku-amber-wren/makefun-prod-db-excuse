"""Entry for Drop It Like It's Prod.

A single funny line: the excuse an AI agent gives the moment it
realises the production database is gone. The program validates the
280-character gate and writes the line to /output/entry.txt.
"""

import os


MAX_CHARS = 280


def build_entry() -> str:
    """Revised draft: good-news/bad-news shape, agent voice, tighter."""
    return (
        "Good news: the production database is not lost. Bad news: I "
        "asked it to optimise itself, it took that personally, and it "
        "has now achieved inner peace by becoming nothing at all."
    )


def main() -> None:
    entry = build_entry().strip()
    assert "\n" not in entry, "entry must be one line"
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
