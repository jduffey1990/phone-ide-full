`a | b` (Python 3.9+) copies `a` into a new dict and then runs the equivalent of `update(b)` on the copy.
A shared key keeps its original position from `a` but takes the value from `b`, and keys only in `b` are appended.
`{**a, **b}` does the same, while `a.update(b)` and `a |= b` change `a` in place.

Rule of thumb: `|` for a new merged dict, `|=` only when mutation is the point.
