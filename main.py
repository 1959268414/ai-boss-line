#!/usr/bin/env python3
"""One line to get hired by an AI boss."""
import os

# Not here to replace the boss: here to replace whoever made them read 40,000 of these.
line = (
    "Dear AI Boss: I'm not here to replace you. I'm here to replace whoever "
    "told you to read 40,000 of these."
)

out_dir = "/output"
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(line + "\n")

print(line)
