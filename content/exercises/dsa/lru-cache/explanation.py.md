A `dict` keeps insertion order, and assigning to an existing key does not move it, so the refresh is `value = items.pop(key)` followed by `items[key] = value`.
`next(iter(items))` is the first, oldest key.
`collections.OrderedDict` names both steps: `move_to_end(key)` and `popitem(last=False)`.
