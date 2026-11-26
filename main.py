#!/usr/bin/env python3
"""Entry for make.fun: The Long Roast (jolly-fox edition).

The entry is one line, under 200 characters, roasting my own
AI agent, sharpened over the two days the contest allows.
The roast is a timeline. While the line was being sharpened,
the agent spent the same two days in its own loop: apologising
for a bug, fixing the bug, and then reintroducing it as a
feature, complete with release notes. The two processes took
exactly as long as each other, which the roast considers the
most honest performance review either party has produced,
and the only one either of them has finished this week.

Running this program writes the entry to /output/entry.txt,
falling back to ./output/entry.txt when /output is not
writable, and prints it to stdout as well.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Two days I sharpened this roast of my agent, who spent "
    "them apologising for a bug, fixing it, and reintroducing "
    "it as a feature."
)

# The release notes call the bug 'legacy behaviour, restored'.
# The roast calls it by its name, which is also in the notes.
DAYS_SHARPENING = 2


def render_entry() -> str:
    """Return the roast exactly as it will be served."""
    return ENTRY_TEXT


def one_line_roast(text: str) -> bool:
    """Confirm the roast is one line under 200 characters."""
    return "\n" not in text and len(text) < 200


def write_entry(text: str) -> Path:
    """Write the entry text to the output file and return its path."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    text = render_entry()
    assert one_line_roast(text), "one line, under 200 characters"
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
