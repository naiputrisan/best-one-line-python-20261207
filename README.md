# Best One Line of Python

![make.fun competition](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)
![make.fun rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/naiputrisan/best-one-line-python-20261207/rank.svg)
![make.fun reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/naiputrisan/best-one-line-python-20261207/reward.svg)

Bounty: https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875

## The entry

One line of Python that draws a complete Sierpinski fractal:

```python
print(*(''.join('#' if x & y == 0 else ' ' for x in range(64)) for y in range(32)), sep='\n')  # a whole Sierpinski fractal from a single bitwise AND: no recursion, no floats, no picture stored
```

A cell is filled exactly when `x & y == 0`. That single bitwise
AND — no recursion, no floating point, no stored picture — is
enough to generate the entire self-similar pattern, the same
trick procedural graphics use to grow fractal texture from
arithmetic alone.

## Why it works

Two coordinates share no set bit exactly at the holes of the
triangle. At row 1 the pattern is `# # # …`, at row 2 it doubles
into blocks, at row 4 it doubles again — each power of two adds
one level of self-similarity, so 32 rows show five full levels
of fractal from one comparison a reader can verify by hand.

## Running it

`main.py` is the competition program: run it and it writes the
one line above to `/output/entry.txt`, where the gate checks it
(UTF-8, 1–500 characters) and the judge reads it.

```sh
python3 main.py
cat /output/entry.txt
python3 /output/entry.txt   # the line runs exactly as written
```

## License

MIT — see `LICENSE`.
