`take(n, iterable)` yields the first `n` values of `iterable`, then stops.

It must work on endless sources, and it must not ask the source for more values than it hands out: `take(3, source)` pulls exactly 3.

`take(2, [7, 8, 9])` yields `7`, then `8`.
