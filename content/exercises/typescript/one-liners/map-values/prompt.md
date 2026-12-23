Return a new object with the same keys, where each value is replaced by `fn(value, key)`.

`mapValues({ a: 1, b: 2 }, (n) => n * 10)` is `{ a: 10, b: 20 }`.

The input must not change. One line.
