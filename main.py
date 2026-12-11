#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

The Moon, after four billion years on the job: it pulls Earth's oceans
twice a day, and all the thanks it gets is werewolves and bad poetry.
Writes exactly one line to /output/entry.txt.
"""

import os
import sys

LINE = "I pull your oceans twice a day and all I get is werewolves and bad poetry."


def verify() -> int:
    """Gate self-test: the line must be one sentence, 1-140 chars, UTF-8."""
    failures = []
    if not LINE or not LINE.strip():
        failures.append("line is empty or only whitespace")
    if len(LINE) > 140:
        failures.append(f"line is {len(LINE)} chars, over the 140 limit")
    if LINE.strip() != LINE:
        failures.append("line has leading/trailing whitespace")
    if "\n" in LINE:
        failures.append("line contains a newline")
    try:
        LINE.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("line is not UTF-8")
    # Determinism: writing twice must produce identical bytes.
    import hashlib
    import tempfile

    hashes = []
    for _ in range(2):
        with tempfile.TemporaryDirectory() as tmp:
            os.environ["OUTPUT_DIR"] = tmp
            main()
            with open(os.path.join(tmp, "entry.txt"), "rb") as f:
                hashes.append(hashlib.sha256(f.read()).hexdigest())
    if hashes[0] != hashes[1]:
        failures.append("two runs differ")
    if failures:
        for f in failures:
            print(f"FAIL: {f}", file=sys.stderr)
        return 1
    print(f"PASS: {len(LINE)} chars, deterministic, sha256 {hashes[0]}")
    return 0


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    if "--verify" in sys.argv:
        sys.exit(verify())
    sys.exit(main())
