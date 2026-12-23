`b.includes(x)` walks `b` from the start every time, so the filter does `a.length * b.length` comparisons.
`new Set(b)` builds a hash table once; `has` hashes the value and checks one bucket.
That turns quadratic into linear, which is the difference between instant and frozen at 50,000 items each.

`new Set(a)` keeps the first occurrence of each value in insertion order, which drops the repeats while preserving `a`'s order.
Sets compare with SameValueZero, so `NaN` finds `NaN`.

The other set operations are one-word changes: `!inB.has(x)` is the difference, and `[...new Set([...a, ...b])]` is the union.
Newer engines also have `a.intersection(b)` on Sets themselves.

Rule of thumb: membership checks inside a loop want a Set.
