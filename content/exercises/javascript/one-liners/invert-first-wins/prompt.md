`invert(obj)` swaps keys and values: `invert({ a: "x", b: "y" })` is `{ x: "a", y: "b" }`.

When several keys share a value, the first of them wins:

`invert({ a: "x", b: "x" })` is `{ x: "a" }`.
