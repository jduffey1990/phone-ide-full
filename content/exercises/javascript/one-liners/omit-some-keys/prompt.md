`omit(obj, keys)` returns a new object with everything in `obj` except the listed keys.

`obj` is not changed.

`omit({ a: 1, b: 2, c: 3 }, ["b", "c"])` is `{ a: 1 }`.
