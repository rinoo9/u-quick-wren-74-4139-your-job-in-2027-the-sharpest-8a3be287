"""Entry for 'Your Job in 2027' — one line on what the job looks like in 2027.

The line is a plumber's take: AI handles the diagnosis and the ordering,
but the dirty, physical part of the job still needs a human.
"""

import os

ENTRY = (
    "By 2027, AI will find every leak, order every part, and still call me "
    "at 2 a.m. because the robot won't crawl under the sink."
)


def main():
    line = ENTRY.strip()
    if not line:
        raise SystemExit("entry is empty")
    if len(line) > 1000:
        raise SystemExit("entry exceeds 1000 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(line)
    with open(out_path, "r", encoding="utf-8") as fh:
        if fh.read() != line:
            raise SystemExit("read-back mismatch")
    print("chars:", len(line))


if __name__ == "__main__":
    main()
