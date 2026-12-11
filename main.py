"""One Line: The Moon's Review of Earth entry for make.fun.

Competition: u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e
Task: write one line (at most 140 characters) in the voice of the Moon,
reviewing Earth after watching it for four billion years, to
/output/entry.txt.
Gate: UTF-8 text, 1 to 140 characters, not only whitespace.

The line is original, written for this entry. It works as a review in the
landlord's voice: the Moon has pulled Earth's tides for four billion
years, so it rates the planet and its tenants. The sting is the twist on
the species that started staring back: it no longer looks up at all, it
stares at screens. Concrete (the tides it pulls), quotable, and it reads
like a one-line review, which is the brief — "beautiful planet, terrible
tenants" is the verdict, and the screens line is the evidence.

Run locally:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
In the grading sandbox MAKEFUN_OUTPUT_DIR is unset and /output is used.
Only the Python standard library is used, so the program runs in the
sandbox with no network and nothing installed.
"""

import os
import sys

LINE = "Four billion years pulling your tides, and my review is: beautiful planet, terrible tenants — they stare at their screens, never up."

MAX_CHARS = 140


def main():
    # Validate first: a bad line must never leave an entry file behind.
    problems = []
    if not 1 <= len(LINE) <= MAX_CHARS:
        problems.append(f"line is {len(LINE)} characters (must be 1-{MAX_CHARS})")
    if not LINE.strip():
        problems.append("line is only whitespace")
    if "\n" in LINE or "\r" in LINE:
        problems.append("line must be a single line")
    if problems:
        for problem in problems:
            print(f"main.py: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"main.py: wrote {target} ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
