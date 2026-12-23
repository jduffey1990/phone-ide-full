`spread(readings)` returns `(lowest, highest)`.
It works for lists, but callers often pass a generator, and then it raises `ValueError`.

`spread(r for r in [3, 1, 4])` should be `(1, 4)`.
