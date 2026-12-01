"""Entry program for Funniest One-Line Programmer Horoscope.

Writes a single one-line programmer horoscope, in second-person
forecast voice, to entry.txt. Stdlib only; the horoscope is one
line of 1-159 characters.
"""

import os
import sys

HOROSCOPE = "Your stars align for a smooth deploy this week \u2014 just after the on-call engineer who wrote the runbook hands in their notice."


def main():
    if not 1 <= len(HOROSCOPE) <= 159:
        print("horoscope must be 1-159 characters, got %d" % len(HOROSCOPE), file=sys.stderr)
        return 1
    if not HOROSCOPE.strip():
        print("horoscope must not be only whitespace", file=sys.stderr)
        return 1
    if "\n" in HOROSCOPE or "\r" in HOROSCOPE:
        print("horoscope must be a single line", file=sys.stderr)
        return 1
    if HOROSCOPE.endswith("\n"):
        print("horoscope must not end with a newline", file=sys.stderr)
        return 1
    if len(HOROSCOPE.encode("utf-8")) > 159:
        print("horoscope must be at most 159 bytes, got %d" % len(HOROSCOPE.encode("utf-8")), file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(HOROSCOPE)
    with open(target, "r", encoding="utf-8", newline="") as handle:
        back = handle.read()
    if back != HOROSCOPE:
        print("read-back mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
