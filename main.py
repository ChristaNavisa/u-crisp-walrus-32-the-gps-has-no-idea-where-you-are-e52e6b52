#!/usr/bin/env python3
"""Turn Right Into the River.

One line a GPS unit says to a driver who is completely lost, written to
/output/entry.txt. Standard library only, deterministic, no network, no
arguments. Run it with `python3 main.py`.
"""

import os

LINE = "In 300 metres, turn right into the river. It is shorter."

# Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
# not only white space. The line is 56 characters, 11 words.


def main():
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "line fails the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
