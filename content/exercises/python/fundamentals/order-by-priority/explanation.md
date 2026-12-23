`order=True` generates `__lt__`, `__le__`, `__gt__` and `__ge__`, each building a tuple of the compared fields in declaration order and comparing tuples.
Declaration order is the sort priority, so `priority` must come before `name`.

Without `compare=False`, a tie on both fields would go on to compare the payload dicts, and `dict < dict` raises `TypeError`.
`field(compare=False)` drops the field from those tuples and from the generated `__eq__` as well.

This is also the standard way to put work items in a `heapq`: an ordered dataclass with the payload excluded.

Rule of thumb: order fields by sort priority, and exclude anything that is not comparable or not identity.
