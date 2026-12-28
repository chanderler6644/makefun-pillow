# One-line entry: your pillow's funniest complaint about you.
import os

ENTRY = "I've absorbed a decade of your drool and 3 a.m. punches, yet somehow I'm the one who gets replaced for \"losing support.\""

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)  # also shown on stdout
