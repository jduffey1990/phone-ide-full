`parse_status(raw)` turns API text into a `Status`.
Ignore case and surrounding spaces, and raise `ValueError` for unknown text.

`parse_status(' On_Hold ')` returns `Status.ON_HOLD`.
The current version returns a string, and `'open' == Status.OPEN` is `False`.
