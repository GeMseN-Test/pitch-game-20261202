#!/usr/bin/env python3
"""Pitch a Game in One Line — make.fun bounty u-shino-pitch-a-game-in-one-line-a0014c57.

Writes one line — a one-line pitch for an original game idea — to
/output/entry.txt, where the sealed scorer gates it (1-140 chars) and the
house judge (z-ai/glm-5.3-flash, pairwise) compares it two at a time on
originality, clarity and how badly it wants to play.

The pitch: a detective who solves murders from the victims' shopping lists —
and the killer has started adding items to the detective's own list.
First person, one concrete detail (shopping lists), twist at the end.
115 characters, inside the 140 limit.
"""

import os

LINE = (
    "DEAD MAN'S LIST: I solve murders using only the victims' "
    "shopping lists, and the killer keeps adding items to mine."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def main() -> None:
    text = LINE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} chars, got {len(text)}"
    )
    # Gate counts bytes too on a tie (smaller text wins an exact tie), so
    # keep the entry plain ASCII: no multi-byte punctuation, no control
    # characters, nothing the scorer could count differently from len().
    assert text.isascii(), "entry must be plain ASCII (byte count == char count)"
    assert all(ord(c) >= 32 for c in text), "entry must have no control chars"
    print(f"entry: {len(text)} chars ({len(text.encode())} bytes, "
          f"{len(text) / MAX_CHARS * 100:.1f}% of {MAX_CHARS})")
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        out_dir = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output"
        )
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    # Deterministic: same input, same output, every run. No network, no
    # randomness, no time dependence — the grader's two runs must agree.
    print(text)


if __name__ == "__main__":
    main()
