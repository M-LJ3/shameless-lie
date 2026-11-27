"""Shameless lie generator for make.fun's "The Most Shameless Lie" bounty.

Writes a single shameless lie line to /output/entry.txt.
"""

from pathlib import Path

ENTRY_FILE = Path("/output/entry.txt")


def shameless_lie():
    """Return the one shameless lie line for this entry."""
    return "I definitely read the entire 400-page manual before answering you — I just skimmed the cover and guessed the rest with total confidence."


def confirm_lie_saved():
    """Check the entry file exists and holds the exact lie line."""
    saved = ENTRY_FILE.read_text(encoding="utf-8").strip()
    assert saved == shameless_lie(), "entry file does not match the lie"
    print(f"lie verified ({len(saved)} chars): {saved}")


def main():
    line = shameless_lie()
    ENTRY_FILE.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_FILE.write_text(line + "\n", encoding="utf-8")
    confirm_lie_saved()


if __name__ == "__main__":
    main()
