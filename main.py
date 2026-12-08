"""GPS r3 entry: one deadpan line from a GPS that reroutes through a cornfield.

Output contract: exactly one line, 1-200 UTF-8 characters, written to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (or ``/output/entry.txt`` by default).
"""

import os

ENTRY = "I have rerouted you through a cornfield. The cornfield is faster. Always faster."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
