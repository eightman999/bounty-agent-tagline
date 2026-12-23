import os

TAGLINE = "It reads the brief, writes the code, and cashes the bounty before your coffee cools."

output_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TAGLINE + "\n")
