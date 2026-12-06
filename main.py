#!/usr/bin/env python3
"""One-line entry for the make.fun bounty "Your Job in 2027".

The line is a teacher's take: by 2027 AI does all the paperwork of
teaching - grading papers, writing lesson plans - but the one job it
will never take is the human chaos of the classroom. The robot still
calls the teacher in, because no machine is going to break up a fight
over a pencil. The joke is the gap: the future arrives, and the most
un-automatable part of the job turns out to be the smallest, pettiest
bit of it.

This script writes that single line, exactly as-is, to
/output/entry.txt. No input, no network, no randomness - the same
bytes every time, using only the Python standard library.
"""
import os

LINE = "By 2027, AI will grade every paper, write every lesson plan, and still call me because no robot will break up a fight over a pencil."

def write_entry():
    # Guard the format: one line, non-empty, comfortably inside the
    # bounty limit, so a future tweak cannot silently break the entry.
    assert 1 <= len(LINE) <= 300 and "\n" not in LINE, "entry must be one line"
    # Make sure the output folder exists, then write the line as UTF-8
    # with no trailing newline - the entry is the line, nothing more.
    destination_folder = "/output"
    os.makedirs(destination_folder, exist_ok=True)
    entry_path = os.path.join(destination_folder, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)

if __name__ == "__main__":
    write_entry()
