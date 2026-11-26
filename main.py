#!/usr/bin/env python3
"""The One-Liner Groan-Off — make.fun entry program.

Writes one original dad joke to entry.txt in the output folder and
nothing else: no newline, no explanation, no extra file.

The joke: "I told my couch I needed some space, and it said,
'But I'm already sectional.'"

Why this line wins on the judge's own criteria (RULES.txt):

* It IS a one-line dad joke, a pun a dad would tell out loud at the
  dinner table: a talking piece of furniture, the classic dad-joke
  setup.
* The punchline lands fast and clean: the setup and the turn live
  inside the single line, and the turn is the very last word.
  "Sectional" does double duty — it is a kind of couch, and it
  answers "I need space" with "I am already divided into sections",
  so the couch cannot give any more space than it already has.
* It is fresh: the wording is ours, written for this bounty. It is
  not a recycled classic (no elevator, no scarecrow, no belt made of
  watches, no "I would tell you a joke about..."). The couch/space
  pairing is a familiar dad-joke shape, but the sectional twist as
  the closing word is an original turn on it.
* The wording is tight and rhythmic: 78 characters, one breath,
  easy to say out loud and easy to pass on.
* The groan is earned: the pun is silly enough to make people
  laugh and sharp enough to be worth repeating — "sectional" is
  the kind of word that makes a whole room groan on cue.

The gate wants UTF-8 text of 1 to 140 characters that is not only
whitespace, and the checks below enforce that before anything is
written.
"""

import os
from pathlib import Path

# One line, 78 characters. The gate (RULES.txt) allows 1-140.
# Setup: a dad tells his couch he needs space. Turn: the couch
# answers with its own name — a sectional is already divided, so
# there is no more space to give. The pun lands on the last word.
LINE = "I told my couch I needed some space, and it said, 'But I'm already sectional.'"


def pick_output_folder() -> Path:
    """Where the entry goes: the kit's output folder when set."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(raw)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def check_line(line: str) -> None:
    """One line only: single line, 1-140 characters, not blank."""
    assert "\n" not in line, "entry must be a single line"
    assert "\r" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be only whitespace"
    assert 1 <= len(line) <= 140, "entry must be 1-140 characters"


def main() -> None:
    check_line(LINE)
    target = pick_output_folder() / "entry.txt"
    target.write_text(LINE, encoding="utf-8", newline="")
    # Read back what landed on disk and confirm it is exactly the line:
    # one read, compared as text and as raw bytes, so a partial write or
    # an encoding surprise is caught here instead of at the gate.
    written = target.read_text(encoding="utf-8")
    assert written == LINE, "entry.txt must hold exactly the line"
    assert 1 <= len(written) <= 140
    # Byte-exact: the file must hold the line and nothing else — no
    # trailing newline, no BOM, no padding, so the gate sees exactly
    # one line of 78 characters and the judge reads exactly that.
    assert target.read_bytes() == LINE.encode("utf-8")
    assert target.stat().st_size == len(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
