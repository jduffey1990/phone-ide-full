`enum` is one of the few TypeScript features that emits code.
`enum Level { Low, Mid, High }` becomes roughly:

```js
var Level = {}
Level[Level["Low"] = 0] = "Low"
Level[Level["Mid"] = 1] = "Mid"
Level[Level["High"] = 2] = "High"
```

Each line writes two properties: `Low: 0` and the reverse mapping `0: "Low"`.
So `Object.keys(Level)` is `["0", "1", "2", "Low", "Mid", "High"]`: integer-like keys always come first in property order, then string keys in insertion order.
Filtering the values for strings keeps exactly the reverse-mapping values, which are the names, in declaration order.

String enums (`Low = "low"`) get no reverse mapping, and a const object with `as const` gets none either.

Rule of thumb: before iterating an enum, know whether it is numeric; or skip the question by using a const object.
