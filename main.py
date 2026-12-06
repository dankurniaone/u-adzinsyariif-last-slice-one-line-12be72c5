"""Last Slice, One Line: the last slice of pizza speaks.

Writes the winning one-liner to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only, no network, deterministic.
"""

import os

LINE = "I'm the slice Dave saved for later at 9pm. It's 3am, and later has a new girlfriend."

MAX_LEN = 140


def main() -> None:
    assert 1 <= len(LINE) <= MAX_LEN, f"line is {len(LINE)} chars, gate is 1-140"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {path} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
