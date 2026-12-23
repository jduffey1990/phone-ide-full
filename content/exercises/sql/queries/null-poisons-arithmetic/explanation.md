`NULL` is "unknown", and unknown plus 4500 is still unknown, so `b.seats * t.price_cents + b.tip_cents` is `NULL` for every booking without a tip.
No error, no warning: Ken's booking just reads as if he paid nothing knowable.

`COALESCE(a, b, ...)` returns its first argument that is not `NULL`.
`COALESCE(b.tip_cents, 0)` turns "no tip recorded" into the number you mean before the addition sees it.

The same thing happens with `||` on strings in both Postgres and SQLite: `'Ada ' || NULL` is `NULL`.
Aggregates are different: `SUM` skips `NULL` rows instead of returning `NULL`.

Rule of thumb: decide what `NULL` means for the business (here, zero), then say so with `COALESCE` at the point of use.
