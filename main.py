"""It Works on My Machine: One Line Excuse.

Writes a single one-line excuse to /output/entry.txt.
The excuse is baked in as a constant: the sandbox has no network,
so nothing is fetched at run time.
"""

import os

ENTRY = (
    "It works on my machine \u2014 because my laptop still had Tuesday's "
    "2 a.m. cache, the undocumented STAGING_MAGIC env var, and our CEO "
    "watching me click it twice at 9:03."
)


def main() -> None:
    # Gate: the entry must be 1-200 characters of UTF-8 text, one line.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
