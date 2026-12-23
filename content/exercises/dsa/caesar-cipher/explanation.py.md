Python's `%` takes the sign of the divisor, so `-1 % 26` is `25` and `(position + shift) % 26` is already correct for a negative shift.
That is a property of Python, not of the algorithm: the same line in most other languages is a bug.

`str.isalpha()` and `str.islower()` are true for letters such as `é`, so use `"a" <= ch <= "z"` to stay inside the 26.
`ord` and `chr` convert between a character and its code.
