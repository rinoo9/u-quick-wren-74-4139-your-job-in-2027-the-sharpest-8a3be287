#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line -- make.fun entry.

Writes one line (one sentence, at most 140 characters) about what AI does
to a tax preparer's job by 2027 to /output/entry.txt.

Pure standard library, deterministic: the same bytes on every run.
No input is read, no network is used, nothing outside this file is needed.
"""

import os

LINE = "By 2027, AI will do my clients' taxes, find deductions I never knew existed, and still make me sign the return myself."


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print("wrote %d characters to %s" % (len(LINE), path))


if __name__ == "__main__":
    main()
