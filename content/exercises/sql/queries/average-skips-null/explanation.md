`AVG(x)` is `SUM(x) / COUNT(x)`, and both halves skip `NULL`s.
Red Rocks Sunrise has a 1000 tip and a missing tip: `AVG(tip_cents)` sees one value and reports 1000, as if every guest tipped.
A tour where nobody recorded a tip gets `NULL`, not 0.

`AVG(COALESCE(b.tip_cents, 0))` turns each missing tip into 0 before the average sees it, so the denominator is every booking.

Sometimes skipping is right: if `NULL` meant "tip not processed yet", including it as 0 would be the lie.
The engine cannot know which you mean.

Postgres returns `numeric` from `AVG` on integers, SQLite returns a float.
Both are the same number here.

Rule of thumb: before averaging a nullable column, say out loud what a `NULL` row should contribute.
