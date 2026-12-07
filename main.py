#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — make.fun one-liner entry.

Writes the tournament-winning line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt).

The line won a 6-candidate pairwise tournament judged on the bounty brief's
own criteria, in order: it really is one such sentence, then how funny it
is, then how specific it is about real code review work, then whether it
sounds like something a person would actually say, then whether the angle
is fresh rather than a stock complaint. Its twist is an inversion — the
passing test IS the failure — and it is specific to review work (a test),
not a generic complaint about variable names or long-open pull requests.
"""

import os
import sys

ENTRY = "The test passes because the test doesn't test anything."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        sys.argv[1] if len(sys.argv) > 1 else "/output"
    )
    text = ENTRY.strip()
    if not text:
        raise SystemExit("entry is empty")
    if text.count(".") + text.count("!") + text.count("?") != 1:
        raise SystemExit("entry must be exactly one sentence")
    if not text.endswith(".") or "test" not in text.lower():
        raise SystemExit("entry must end with a period and be about a test")
    if len(text) > 80:
        raise SystemExit("entry must stay a tight one-liner")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write atomically so a crash can never leave a half-written entry behind.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(text)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, path)
    print(f"wrote {path}: {len(text)} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
