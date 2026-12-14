#!/usr/bin/env python3
"""Write the one-line late excuse entry to /output/entry.txt.

Deterministic: the same single sentence on every run, stdlib only.
The output directory can be overridden with MAKEFUN_OUTPUT_DIR for
local testing; the grader runs with the default /output.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 I set three alarms, "
    "and all three agreed I deserved better."
)


def main() -> None:
    # Gate check, kept in code so a future edit cannot silently break it:
    # the sealed scorer accepts 1-160 UTF-8 characters.
    assert 1 <= len(EXCUSE) <= 160, len(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
