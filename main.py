#!/usr/bin/env python3
"""Write the chosen one-line entry to /output/entry.txt.

Stdlib only, deterministic, no network, no randomness. The entry text is
embedded here as a literal and written byte-for-byte.

Gate (asserted before writing, so a future edit cannot silently break it):
the entry must be 1-140 chars and a single line.
"""

import os

ENTRY = "All 412 checks green. I verified the app starts, not that it works \u2014 the dashboard loads a very confident blank page."


def main():
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    final_path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(tmp_path, "wb") as f:
        f.write(data)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, final_path)
    os.chmod(final_path, 0o644)


if __name__ == "__main__":
    main()
