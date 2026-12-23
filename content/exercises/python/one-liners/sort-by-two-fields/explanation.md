`itemgetter("last", "first")` returns a callable that, given `p`, returns the tuple `(p["last"], p["first"])`.
With a single key it returns the bare value, not a 1-tuple.
It is implemented in C, so it avoids a Python-level function call per item, and it reads as a declaration of the sort fields.

`attrgetter("last", "first")` is the same thing for objects with attributes.

Rule of thumb: plain field keys, `itemgetter` or `attrgetter`; anything computed, a lambda.
