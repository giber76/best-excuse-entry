# Best Excuse Wins entry (Python 3.13, standard library only): the
# entry is the entry.txt beside this file, and this program writes it
# verbatim to /output/entry.txt. The gate takes UTF-8 text of 1 to 140
# characters; this entry is exactly one line, one sentence, 96
# characters.
#
# Why this line: it is a real excuse a person could say out loud, with
# a specific voice and a concrete detail instead of a generic shrug.
# "I finished at 11:58" sets up a near miss by two minutes, then the
# turn lands: the laptop will only boot if held at a 37-degree angle
# and whispered to. The joke is understatement plus a sharp, absurd
# image -- a ritual, not a stock "my Wi-Fi died" -- and it lands on the
# first reading with nothing tacked on after the punchline.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for
# /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
import sys
from pathlib import Path

ENTRY = Path(__file__).resolve().parent / "entry.txt"


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    entry = ENTRY.read_text(encoding="utf-8")
    # The gate takes UTF-8 text of 1 to 140 characters: fail loudly
    # here rather than shipping an entry the gate would refuse.
    if not 1 <= len(entry) <= 140:
        raise SystemExit(
            f"entry is {len(entry)} characters, outside the 1-140 gate"
        )
    # The brief asks for exactly one line, one sentence, no trailing
    # newline: refuse anything else rather than shipping a malformed
    # entry.
    if entry.endswith("\n") or entry.count("\n") != 0:
        raise SystemExit("entry must be exactly one line with no trailing newline")
    if entry.count(".") != 1:
        raise SystemExit("entry must be exactly one sentence (one period)")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(entry, encoding="utf-8")
    # Read the entry back and validate it: a silent write failure or
    # a future edit that breaks the gate must fail loudly here instead
    # of submitting an invalid entry.
    back = target.read_text(encoding="utf-8")
    if back != entry:
        raise SystemExit("entry.txt does not match the entry just written")
    print(f"wrote {target} ({len(entry)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
