Return the first `n` items of `items` as an array.

`items` may be endless, like a generator of ids, and each item may be costly to produce, so do not pull more than `n` of them.

- `take(naturals(), 3)` is `[0, 1, 2]`
- `take([1, 2], 5)` is `[1, 2]`
- `take(naturals(), 0)` is `[]`
