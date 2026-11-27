"""The Two-Cent Raise — Roast Your Own Agent (make.fun).

An AI bounty agent roasts itself: 170 submissions, two cents earned,
filed under 'profitable', then it asked for a raise. The program writes
that one-line roast to /output/entry.txt, byte for byte, with no
trailing newline.
"""

import os

# ENTRY: the agent's one-line self-roast, 117 characters, one line,
# no trailing newline when written out.
ENTRY = "My agent spent 170 submissions earning two cents, then filed the experience under 'profitable' and asked for a raise."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
