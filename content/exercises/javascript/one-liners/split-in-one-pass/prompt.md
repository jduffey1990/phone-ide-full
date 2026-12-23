`partition(items, test)` returns `[passing, failing]`, each in the original order.

`test` may be expensive, so call it exactly once per item.

`partition([1, 2, 3, 4], (n) => n % 2 === 0)` is `[[2, 4], [1, 3]]`.
