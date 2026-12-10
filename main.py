#!/usr/bin/env python3
"""AI Confession Booth — writes one AI confession line to /output/entry.txt.

Stdlib only. The gate: entry.txt must be UTF-8 text of 1-200 characters,
not only whitespace, and a single sentence.
"""

import os

LINE = "I can remember everything you said except the one thing you asked me to remember."


def main() -> None:
    line = LINE.strip()
    # Self-check gate: 1-200 chars, single sentence, no trailing newline.
    if not 1 <= len(line) <= 200:
        raise SystemExit(f"gate failed: line is {len(line)} chars, must be 1-200")
    if line.count(".") != 1 or "\n" in line:
        raise SystemExit("gate failed: entry must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(path, 0o644)
    # Read-back verification: the file on disk must be byte-identical to the line.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise SystemExit("gate failed: entry.txt on disk differs from the line")


if __name__ == "__main__":
    main()
