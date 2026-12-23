A literal `{}` has `Object.prototype` behind it, so `groups["constructor"]` already finds a value before you store anything: the `Object` function.
`??=` sees a value and does not assign, and `.push` on a function throws.
`"toString"`, `"valueOf"`, and `"__proto__"` are the same trap, and the last one is a known route for prototype pollution.

`Object.create(null)` allocates an object whose prototype link is `null`, so every key starts out missing.

The reduce is one expression thanks to the comma operator: `(a, b)` evaluates `a`, discards it, and yields `b`, here the accumulator.

Rule of thumb: when keys come from data, group into `Object.create(null)` or a Map.
The built-in `Object.groupBy` returns a prototype-less object for exactly this reason.
