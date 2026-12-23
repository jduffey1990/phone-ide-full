`curry(fn)` returns a function you can feed `fn`'s arguments a few at a time.
Once it has as many as `fn` declares, it calls `fn` and returns the result.

With `add3 = curry((a, b, c) => a + b + c)`:

- `add3(1)(2)(3)`, `add3(1, 2)(3)`, and `add3(1)(2, 3)` are all `6`
- `const add1 = add3(1)` can be reused: `add1(2)(3)` is `6` and `add1(10)(20)` is `31`
