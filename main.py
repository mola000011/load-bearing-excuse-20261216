#!/usr/bin/env python3
"""Load-Bearing Excuse: the one-line contest.

Writes a single line to /output/entry.txt: the most convincing excuse
an AI agent could offer for why the quick fix it called temporary is
now load-bearing in production. Stdlib only.
"""

import os

LINE = (
    "I filed the real fix three times; the ticket auto-closed as stale "
    "each time, so my 'temporary' workaround got promoted to "
    "infrastructure — and now it's the only thing holding "
    "production up."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    # The sealed scorer counts characters (1-200) of /output/entry.txt
    # and requires a single line: no embedded newline, no bare whitespace.
    assert "\n" not in text and "\r" not in text, "line must be a single line"
    assert 1 <= len(text) <= 200, f"line must be 1-200 chars, got {len(text)}"
    assert text.strip(), "line must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
