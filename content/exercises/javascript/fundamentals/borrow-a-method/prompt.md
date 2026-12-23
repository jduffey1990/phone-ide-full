`hasOwn(obj, key)` is `true` when `obj` has its own property `key`, not an inherited one.

It must work even on objects whose own `hasOwnProperty` is missing or replaced:

- `hasOwn({ a: 1 }, "a")` is `true`
- `hasOwn({ a: 1 }, "toString")` is `false`
- `hasOwn(Object.create(null), "a")` is `false`, without throwing
- `hasOwn({ hasOwnProperty: () => true }, "x")` is `false`

Write it the way it was done before `Object.hasOwn` existed.
