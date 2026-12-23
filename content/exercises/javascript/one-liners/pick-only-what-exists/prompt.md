`pick(obj, keys)` returns a new object with just those keys of `obj`.

A key that `obj` does not have itself is not created, not even as `undefined`, and inherited keys like `toString` do not count.

`pick({ a: 1, b: 2 }, ["a", "z"])` is `{ a: 1 }`, and its keys are `["a"]`.
