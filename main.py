#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late (u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010).

One line, 199 characters max, answering the brief in one clean shot. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
import pathlib

LINE = (
    "Sorry I am late: my alarm went off and I negotiated with it like a subscription renewal, and somehow it won before I even opened my eyes."
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
