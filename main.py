"""Your Fridge's Worst Advice - Make Fun entry (Akun 1, @walta-exchange).

Writes one line of terrible advice from a fridge to its owner into
entry.txt. Pure Python standard library, no network, no external files.
"""

import os


ENTRY = (
    "Eat the whole cake at 2 a.m. \u2014 calories can't find you in the dark, "
    "and I'm keeping the light off for your health."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
