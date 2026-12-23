`uniqueBy(items, keyOf)` keeps the first item for each key and drops later ones, in the original order.

Right now it keeps the wrong item for repeated keys.

With `items = [{ id: 1, v: "a" }, { id: 2, v: "b" }, { id: 1, v: "c" }]`, `uniqueBy(items, (x) => x.id)` is `[{ id: 1, v: "a" }, { id: 2, v: "b" }]`.
