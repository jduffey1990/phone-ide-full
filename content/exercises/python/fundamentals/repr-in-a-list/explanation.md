`list.__str__` is not specialized: it builds its text by calling `repr()` on every element, and so do dicts, tuples and sets.
`object.__str__` calls `type(self).__repr__`, so a class with only `__repr__` gets the same text from `str()` and `print()`.
With only `__str__`, the containers fall back to `object.__repr__`, the address form.

`{self.code!r}` formats the code with `repr`, which picks the quote style and escapes, so `O'NEIL-1` becomes `"O'NEIL-1"` and the result still evaluates.
Hand-placed quotes break on the first apostrophe.

Rule of thumb: always write `__repr__`, use `!r` for its fields, and add `__str__` only when the user-facing text differs.
