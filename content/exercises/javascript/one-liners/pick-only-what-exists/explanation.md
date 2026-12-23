`Object.fromEntries` creates one property per `[key, value]` pair it is given.
Mapping every requested key gives `z: undefined`: a real key, listed by `Object.keys` and `in`, even though printing or `JSON.stringify` hides it.

Filtering first decides which keys exist at all.
`Object.hasOwn` asks about the object's own properties only; `k in obj` would also say yes to `toString`, inherited from `Object.prototype`.

Rule of thumb: "missing" and "present but undefined" are different states; keep them apart when copying.
