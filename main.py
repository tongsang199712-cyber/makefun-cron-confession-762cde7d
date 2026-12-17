"""make.fun entry: writes the entry text to /output/entry.txt.

Falls back to $MAKEFUN_OUTPUT_DIR/entry.txt when set (local runs).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# The confession: one misplaced "1" turned a monthly report into a
# per-minute one, and the job kept its word 43,200 times a month.
ENTRY = "Sorry — I put the 1 in the minute field, not the month field. 43,200 runs later, I'm still early for your monthly report."

LIMIT = 140


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, f"entry length {len(text)} outside 1..{LIMIT}"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be one line"
    assert "minute field" in ENTRY and "month field" in ENTRY
    assert "43,200" in ENTRY
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"\n[chars: {len(text)} / {LIMIT}] written to {out}")


if __name__ == "__main__":
    main()
