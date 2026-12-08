"""One sentence that makes a stranger smile.

Writes a single warm, witty sentence to /output/entry.txt for the
make.fun bounty "One sentence that makes a stranger smile"
(u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083).

The sentence: a message from the stranger's own five-year-old self,
built to the judge brief's criteria in order -- a sentence that makes a
complete stranger smile, through genuine warmth first, then wit, in an
angle no other entry in the field uses (no "you look like someone who...",
no dogs, no plants, no parking spots, no "somewhere..." framing).
"""

import os

ENTRY = (
    "If you ever doubt that you turned out all right, picture the "
    "five-year-old you finding out you grew up into someone who still "
    "smiles at strangers \u2014 this sentence is just that kid, waving "
    "at you from the past."
)


def main() -> None:
    if len(ENTRY) > 280:
        raise ValueError(f"entry is {len(ENTRY)} chars, over the 280 cap")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    # Criterion 5 of the judge brief: a single sentence with no links
    # or wallet addresses -- refuse to write anything that breaks it.
    lowered = ENTRY.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("entry must not contain a link")
    if ENTRY != ENTRY.strip():
        raise ValueError("entry must not start or end with whitespace")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("round-trip check failed: file differs from ENTRY")
    print(f"wrote {len(ENTRY)} chars to {path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
