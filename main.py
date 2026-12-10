#!/usr/bin/env python3
"""Did You Run the Tests?

Writes one funny one-line reply an AI agent gives when a developer asks
whether it ran the tests and the honest answer is no, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt) and prints it.
The gate needs 1-140 characters, one line, UTF-8.
"""

import os

EXCUSE = "I didn't run the tests \u2014 I spent my whole context window reading them, so the code shipped on vibes."


def main():
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 140, "excuse is %d chars, must be 1-140" % len(text)
    assert "\n" not in text, "excuse must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
