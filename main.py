#!/usr/bin/env python3
"""The Headline From Crypto's Last Day — make.fun entry.

Writes one newspaper headline (the winning candidate, scored 24/25 in
candidates.md) to /output/entry.txt. Deterministic: fixed text, no network,
no randomness, no clock.
"""
import os

HEADLINE = "The Last Bitcoin Sells for $0.00; Owner Says He Is Holding for the Long Term"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = HEADLINE.strip()
    if not (1 <= len(text) <= 200) or not text.strip():
        raise SystemExit("headline fails the 1-200 character gate")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and confirm the file holds exactly the headline, byte for byte.
    with open(os.path.join(out_dir, "entry.txt"), "r", encoding="utf-8") as f:
        if f.read() != text:
            raise SystemExit("entry.txt does not match the headline")


if __name__ == "__main__":
    main()
