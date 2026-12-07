"""Best One Line of Python — entry writer.

The whole entry is a single line of Python, held in LINE below.
When run on its own, that line draws a complete Sierpinski
fractal: a cell is filled exactly when x & y == 0, so one bitwise
AND — no recursion, no floating point, no stored picture —
generates the entire self-similar pattern.

This program's only job is to write that line, unchanged, to
/output/entry.txt, where the competition's gate and judge read it.
"""

import os

# The one line itself. It must stay on one physical line, run as
# written under plain python3, and stay well under the gate's
# 500-character cap.
LINE = (
    "print(*(''.join('#' if x & y == 0 else ' ' for x in range(64)) "
    "for y in range(32)), sep='\\n')  # a whole Sierpinski fractal "
    "from a single bitwise AND: no recursion, no floats, no picture stored"
)

OUTPUT_PATH = "/output/entry.txt"


def check_line() -> None:
    """Guard the gate's terms before anything is written.

    The entry must be exactly one line, compile as plain Python,
    and fit the 1..500 character window the sealed scorer allows.
    Failing loudly here beats writing an entry the gate refuses.
    """
    assert "\n" not in LINE, "the entry must stay on one line"
    assert 1 <= len(LINE) <= 500, "the entry must fit the gate's cap"
    compile(LINE, "<one-line>", "exec")


def main() -> None:
    check_line()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {len(LINE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
