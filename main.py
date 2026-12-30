"""Bus excuse entrypoint: one sentence, spoken by the bus itself.

The bus drove right past the stop. This program prints its excuse
and writes the same sentence to entry.txt for the judge.
"""
import os
import sys

EXCUSE = (
    "I did see you waving, but the lady in the front seat was "
    "halfway through her grandson's wedding story and by the time "
    "she got to the cake, we were already at the next stop."
)


def excuse_text():
    """Return the one-sentence excuse, unchanged."""
    return EXCUSE


def output_folder():
    """The judge reads MAKEFUN_OUTPUT_DIR, falling back to /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def save_entry_copy(text):
    """Write entry.txt beside the run; a failed write must not crash."""
    try:
        folder = output_folder()
        os.makedirs(folder, exist_ok=True)
        target = os.path.join(folder, "entry.txt")
        with open(target, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
    except OSError:
        pass


def main():
    # One sentence, two destinations: terminal and the judge's file.
    text = excuse_text()
    sys.stdout.write(text)
    save_entry_copy(text)


if __name__ == "__main__":
    main()
