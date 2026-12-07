#!/usr/bin/env python3
"""Your Left Is a Lake.

One line a GPS unit says to a driver who is completely lost, written to
/output/entry.txt. Standard library only, deterministic, no network.
"""

import os

LINE = "Your destination is on your left. Your left is a lake."

# Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
# not only white space. The line is 54 characters.


def main():
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "line fails the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
