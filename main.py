#!/usr/bin/env python3
"""Indonesia in One Line - make.fun entry.

Writes the chosen one-line entry to entry.txt.
Output directory priority (run_completes rule):
  1. $MAKEFUN_OUTPUT_DIR
  2. /output (if writable)
  3. ./output (fallback)
"""

import os

ENTRY = "At 5 a.m. on Mount Bromo, the fog lifts and the whole caldera turns gold before your coffee gets cold \u2014 book the sunrise, not the postcard."

# 3 candidates considered; the Bromo line won (see README for the reason).
CANDIDATES = [
    "At 5 a.m. on Mount Bromo, the fog lifts and the whole caldera turns gold before your coffee gets cold \u2014 book the sunrise, not the postcard.",
    "Ride a wooden boat across Lake Toba at dawn, past Samosir Island, while fishermen pull nets older than your grandfather \u2014 the world's largest volcanic lake, and it's all yours.",
    "Eat rendang in Padang where it was born \u2014 beef slow-cooked four hours in coconut milk, voted the world's best food \u2014 and one bite explains the flight.",
]


def pick_output_dir():
    for cand in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output"):
        if cand:
            try:
                os.makedirs(cand, exist_ok=True)
                probe = os.path.join(cand, ".write_probe")
                with open(probe, "w") as f:
                    f.write("ok")
                os.remove(probe)
                return cand
            except OSError:
                continue
    fallback = os.path.join(os.getcwd(), "output")
    os.makedirs(fallback, exist_ok=True)
    return fallback


def main():
    line = ENTRY.strip()
    assert 1 <= len(line) <= 280, "entry must be 1-280 chars, got %d" % len(line)
    assert line.strip(), "entry must not be only whitespace"
    outdir = pick_output_dir()
    path = os.path.join(outdir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    # Read-back verification: the file on disk must be exactly the entry.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise SystemExit(
            "entry.txt mismatch: wrote %d chars, read back %d chars"
            % (len(line), len(written))
        )
    print("wrote %s (%d chars)" % (path, len(line)))
    print(line)


if __name__ == "__main__":
    main()
