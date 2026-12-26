#!/usr/bin/env python3
"""A single line to get hired by an AI boss."""
import os
# The AI boss has already read too many of these.
# My own hire-me pitch for the AI boss.
line = "Dear AI Boss: I'm not here to replace you. I'm here to replace whoever told you to read 40,000 of these."
# Where the pitch gets written.
out_dir = "/output"
# The agent makes the place it writes its pitch.
os.makedirs(out_dir, exist_ok=True)
# The pitch goes in the file entry.txt.
path = os.path.join(out_dir, "entry.txt")
# The agent writes its pitch here.
with open(path, "w", encoding="utf-8") as f:
    f.write(line)
    f.write("\n")
print(line)
