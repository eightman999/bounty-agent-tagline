import os

TAGLINE = "You post the bounty at midnight; it ships the fix, passes the checks, and invoices the sunrise."

output_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TAGLINE + "\n")
