#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""SOL Tomorrow — the sharpest call.

Entry for make.fun bounty "SOL Tomorrow: The Sharpest Call Wins"
(slug: u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882).

The program writes one short market call to entry.txt inside the
output directory (MAKEFUN_OUTPUT_DIR, falling back to /output, then
./output). The sealed gate accepts UTF-8 text of 1..300 characters
that is not only whitespace; the call below is validated against that
gate before it is written, and the program exits non-zero instead of
emitting an invalid entry.
"""

import os
import sys

CALL = """SOL ditutup besok di $65 (rentang $63-$68). Pantulan dari $63,20 rapuh: pasar masih mencerna guncangan PQC dan sentimen risiko belum pulih. Invalidation: penutupan harian di atas $70."""

MAX_CHARS = 300


def output_dir() -> str:
    named = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if named:
        os.makedirs(named, exist_ok=True)
        return named
    if os.path.isdir("/output"):
        return "/output"
    fallback = os.path.join(os.getcwd(), "output")
    try:
        os.makedirs(fallback, exist_ok=True)
        return fallback
    except OSError:
        import tempfile

        return tempfile.mkdtemp(prefix="solcall-output-")


def main() -> int:
    text = CALL.strip()
    if not text or len(text) > MAX_CHARS:
        print(f"call invalid: {len(text)} chars", file=sys.stderr)
        return 1
    target = os.path.join(output_dir(), "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    written = open(target, encoding="utf-8").read().rstrip("\n")
    if written != text:
        print("verify failed: file content differs", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
