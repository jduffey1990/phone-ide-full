`d.items()` is a view, not a copy, and because keys are unique and values are hashable here, it registers as set-like.
`&` between two items views builds a real `set` of the `(key, value)` tuples present in both, and `dict()` turns those pairs back into a dict.

`old.keys() & new.keys()` is the common mistake: it finds keys present in both regardless of their values.

Rule of thumb: `keys()` views support `&`, `|`, `-` and `^` directly, and `items()` views do too when the values are hashable.
