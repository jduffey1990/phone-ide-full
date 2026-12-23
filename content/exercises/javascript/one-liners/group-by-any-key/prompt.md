`groupBy(items, keyOf)` returns an object mapping each key to the items that have it, in their original order.

`groupBy(["apple", "avocado", "beet"], (w) => w[0])` is `{ a: ["apple", "avocado"], b: ["beet"] }`.

Keys come from data, so any string must work as a key, including `"constructor"` and `"toString"`.
