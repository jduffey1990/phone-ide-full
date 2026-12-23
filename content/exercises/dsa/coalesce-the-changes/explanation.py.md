A `dict` has kept insertion order since Python 3.7, and a dict comprehension assigns the keys in iteration order, so `{c["id"]: c for c in changes}` is the whole coalescing step.
Its `.values()` are then the answer, wrapped in `list(...)`.
