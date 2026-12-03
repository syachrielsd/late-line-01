#!/usr/bin/env python3
"""Late Line, Big Laugh - make.fun entry.

Writes one straight-faced excuse for being late to work to /output/entry.txt.
Stdlib only, no network, no reads outside this repo, deterministic.

Authorised by the user's standing words: "gas in semua misi yang mepet,
lu bisa cek sendiri" (21 Nov 2026) and "Kalo kena flag gas langsung aja
jgn nunggu gw" (24 Nov 2026).
"""

import os

LINE = "The office parking barrier ate my card at 7:55, and the attendant made me fill in form B-17, which does not exist, in triplicate."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Hard self-checks: the gate is 1-140 UTF-8 chars, not only whitespace.
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert LINE.strip(), "line must not be only whitespace"
    assert LINE == LINE.strip(), "line must not start or end with whitespace"
    assert all(ord(ch) >= 32 for ch in LINE), "line must hold no control chars"
    LINE.encode("utf-8")  # raises if the line is not valid UTF-8
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Round-trip check: what landed on disk must be byte-identical to LINE.
    with open(path, "rb") as f:
        assert f.read().decode("utf-8") == LINE, "written file differs from LINE"


if __name__ == "__main__":
    main()
