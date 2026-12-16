#!/usr/bin/env python3
"""One-Liner Laughs: A Beginner's Joke Bounty entry.

Design notes, revised after a first read-through: the joke works as
a rule-of-three escalation. Beat one is mundane and relatable --
muting the family group chat for a week. Beat two raises the stakes
with a suspiciously exact unread count (412 messages, funnier than a
round 400 because it sounds counted, not invented) and two fights.
Beat three breaks reality: a wedding the narrator apparently
attended without being there. Keeping that impossible event last,
in flat past-tense wording, lets the punchline land on the final
words with no explanation, and the whole sentence reads cleanly
aloud in one breath -- important for a judged one-liner, where the
first reading is usually the only reading.
"""

import os
from pathlib import Path

LINE = (
    "I muted the family chat for a week and returned to 412 messages, "
    "two fights, and a wedding I'd apparently attended."
)


MIN_CHARS = 1
MAX_CHARS = 200


def validate(line: str) -> None:
    """Enforce the bounty limits before anything is written.

    Checks, in order: real (non-whitespace) content, the 1-200
    character window, and single-line shape -- no embedded newline
    or carriage return, and no leading/trailing padding that would
    silently inflate the judged length.
    """
    if not line.strip():
        raise ValueError("entry must contain real text, not whitespace")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing spaces")


def main() -> None:
    validate(LINE)

    # Grader contract: write entry.txt under MAKEFUN_OUTPUT_DIR,
    # falling back to /output when the variable is unset.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
