`dict.fromkeys(items)` walks the list once and inserts each item as a key.
Inserting a key that is already there does nothing, so the dict ends up holding each item once, in the position where it was first inserted.
Since Python 3.7 a dict keeps keys in insertion order, and `list(...)` reads them back in that order.

A `set` also drops repeats, but it orders items by hash, not by arrival, so `list(set([3, 2, 1]))` comes back as `[1, 2, 3]`.

Rule of thumb: reach for `dict.fromkeys` when you need "unique, in the order I saw them", and `set` when order does not matter.
