#!/usr/bin/env python3
"""make.fun entry: "A Dog's One-Line Yelp Review" (u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9).

Writes one-line Yelp review, stars and all, in a dog's voice to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt),
the file the program/v1 harness scores. Prints only the entry line itself.
Python 3, standard library only. No network.
"""

import os

ENTRY = 'One star: the vacuum. It eats my crumbs, screams at nothing, and has never once shared. Would not recommend. Would bark again.'

# The sealed gate refuses an entry that is empty or over the limit,
# so refuse to write one instead of shipping a bad file.
if not ENTRY.strip() or len(ENTRY) > 200:
    raise SystemExit(f"entry is {len(ENTRY)} chars; limit is 200")

# Second check: the entry must be exactly as the bounty asks, with no
# double spaces.
if "\n" in ENTRY:
    raise SystemExit("entry must be a single line")
if "  " in ENTRY:
    raise SystemExit("entry has a double space")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
