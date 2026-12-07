#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest — Make.fun one-liner entry.

Writes the entry text to /output/entry.txt.
Deterministic, no network, no input files.
"""

import os

ENTRY = "My smart lock updated overnight, decided I was a guest, and made me reapply for entry to my own flat."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

# Verified locally: entry is 101 chars, 1 line, byte-identical across runs.
