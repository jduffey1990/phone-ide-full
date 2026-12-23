Make `Range` iterable, so `[...new Range(1, 4)]` is `[1, 2, 3]` and `for (const n of range)` works.
It goes from `start` up to, but not including, `end`.

Iterating the same range twice gives the same numbers both times, even when one loop over it is nested inside another.
