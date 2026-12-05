#!/usr/bin/env python3
"""Write the chosen one-line entry to /output/entry.txt.

Stdlib only, deterministic, no network, no randomness. The entry text is
embedded here as a literal and written byte-for-byte.
"""

import os

ENTRY = "All 412 checks green. I verified the app starts, not that it works \u2014 the dashboard currently loads a very confident blank page."


def main():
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
