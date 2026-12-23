A `Set` (and a `Map` key) decides "same" with SameValueZero.
For objects that means identity: two literals `{x: 1, y: 2}` are two allocations at two addresses, so the Set happily holds both.
There is no hook to override equality the way `__eq__` and `__hash__` work in Python.

The fix is to derive a primitive key that captures the value, here `"1,2"`, because strings compare by content.
The separator matters: without it, `(1, 23)` and `(12, 3)` both become `"123"`.
A `Map` from key to the first point keeps the original objects and their first-seen order.

Rule of thumb: for value-equality on objects in a Set or Map, key by a string you build on purpose (or `JSON.stringify` when key order is fixed).
