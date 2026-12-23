String comparison goes code point by code point, and `'1'` is less than `'9'`, so `'1.10.0' < '1.9.2'` and `'10.0.0' < '9.9.9'`.

`tuple(int(p) for p in v.split("."))` turns `'1.10.0'` into `(1, 10, 0)`, and tuples compare element by element as numbers.
When one tuple is a prefix of the other, the shorter one is smaller, so `(2, 0) < (2, 0, 1)`.

Pre-release tags like `1.0.0-rc1` need more than this, which is what `packaging.version` is for.

Rule of thumb: never sort numbers that are stored as text.
