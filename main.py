"""Funniest CAPTCHA One-Liner entry.

Writes a single line, spoken by a CAPTCHA challenge to the human
trying to prove they are not a robot, to /output/entry.txt.

Pure standard library, deterministic, no network.
"""

import os
import sys

LINE = "You've clicked every traffic light correctly. Suspiciously correctly. Please prove you're human by failing at something."


def main() -> int:
    # Built-in gate self-check: non-blank, single line, 1-200 characters.
    if not LINE.strip():
        print("error: line is blank", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 200:
        print(f"error: line is {len(LINE)} characters, must be 1-200", file=sys.stderr)
        return 1

    text = LINE + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    except OSError:
        fallback_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(fallback_dir, exist_ok=True)
        with open(os.path.join(fallback_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
