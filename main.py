#!/usr/bin/env python3
"""The Internet in One Word — v3: Mousetrap.

Writes a single word to /output/entry.txt: the one word that
describes the whole internet. The cheese is free — the content,
the wifi, the account — so you walk in yourself, and then SNAP:
you cannot leave. A mousetrap is a trap you volunteer for,
and the whole internet runs on free cheese.
"""
import os

WORD = "Mousetrap"  # Free cheese. You walk in. SNAP. You never leave.
# Nine letters, one word: the whole internet is a trap with free bait.


def main():
    os.umask(0o022)
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
