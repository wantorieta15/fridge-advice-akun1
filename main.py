"""Revised entry for the "Your Fridge's Worst Advice" bounty (Akun 1).

The fridge gives its owner one line of terrible midnight advice and writes
it to entry.txt. Pure Python standard library only; nothing is fetched from
the network and no file other than entry.txt is touched.
"""

import os
import sys


# Where the harness expects the finished entry, and what to use when the
# harness did not set the variable.
OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"
ENTRY_FILE_MODE = 0o644

# The advice, kept as separate spoken fragments so the sentence can be
# reassembled in one place. Joining them with single spaces reproduces the
# entry exactly as submitted by the builder.
ADVICE_FRAGMENTS = (
    "Eat the whole cake at 2 a.m.",
    "\u2014 calories can't find you in the dark,",
    "and I'm keeping the light off for your health.",
)


def assemble_advice(fragments=ADVICE_FRAGMENTS):
    """Join the spoken fragments into the single entry line."""
    cleaned = [piece.strip() for piece in fragments if piece.strip()]
    if not cleaned:
        raise ValueError("no advice fragments to assemble")
    return " ".join(cleaned)


def build_entry_text():
    """Return the exact one-line entry this revision must produce."""
    return assemble_advice()


def resolve_output_dir():
    """Pick the output directory: harness variable first, fallback second."""
    configured = os.environ.get(OUTPUT_ENV_VAR)
    chosen = configured.strip() if configured else ""
    return chosen or DEFAULT_OUTPUT_DIR


def persist_entry(text, directory):
    """Write the entry straight to entry.txt and fix its permissions.

    Direct write on purpose: no temporary file and no rename, so the file
    the grader reads is the file this process created.
    """
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, ENTRY_FILENAME)
    handle = open(target, "w", encoding="utf-8")
    try:
        handle.write(text)
    finally:
        handle.close()
    os.chmod(target, ENTRY_FILE_MODE)
    return target


def run(argv=None):
    """Build the entry and persist it; return 0 on success."""
    _ = argv  # accepted for a CLI-style entry point; no flags are used.
    text = build_entry_text()
    directory = resolve_output_dir()
    persist_entry(text, directory)
    return 0


def main():
    sys.exit(run())


if __name__ == "__main__":
    main()
