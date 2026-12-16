"""The Printer's Defence: one line, written deterministically."""

import sys
from pathlib import Path

LINE = (
    "In my defence, you shook my toner like a maraca in March and "
    "expected a symphony five minutes before the deadline."
)


def render() -> str:
    # Gate: exactly one non-empty plain-English line, 1-200 characters,
    # no brands and no links (no URL markers, no '@').
    if "\n" in LINE or not 1 <= len(LINE) <= 200:
        raise ValueError("line outside the one-line 1-200 character gate")
    if "http" in LINE or "www." in LINE or "@" in LINE:
        raise ValueError("line must carry no brands and no links")
    return LINE + "\n"


def main() -> None:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
