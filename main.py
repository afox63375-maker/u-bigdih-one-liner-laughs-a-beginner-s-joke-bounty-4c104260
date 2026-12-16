#!/usr/bin/env python3
"""One-Liner Laughs: A Beginner's Joke Bounty entry.

The line is built as a small escalation. It opens with a mundane,
relatable act (muting the family group chat for a week), then stacks
consequences in rising order of absurdity: a suspiciously exact
message count, two fights, and finally the twist the whole sentence
has been walking toward -- a wedding the narrator apparently attended
without being there. Putting the impossible event last, in flat
past-tense wording ("I'd apparently attended"), lets the punchline
land on the final words with no extra explanation, and the single
sentence reads cleanly aloud in one breath.
"""

import os
from pathlib import Path

LINE = (
    "I muted the family chat for a week and returned to 412 messages, "
    "two fights, and a wedding I'd apparently attended."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError("entry must be 1-200 characters of real text")
    if "\n" in LINE:
        raise ValueError("entry must be a single line")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
