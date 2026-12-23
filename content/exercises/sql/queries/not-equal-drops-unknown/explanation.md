For Dana, `city` is `NULL`, so `city <> 'Denver'` evaluates to unknown, not true.
`WHERE` keeps a row only when its condition is true, so Dana disappears even though she is plainly not a known Denver customer.

`a IS DISTINCT FROM b` is a comparison that treats `NULL` as an ordinary value: `NULL IS DISTINCT FROM 'Denver'` is true, and `NULL IS DISTINCT FROM NULL` is false.
It works in Postgres and in SQLite 3.39 and later.
The long-hand version, `city IS NULL OR city <> 'Denver'`, works everywhere.

Rule of thumb: every time you write `<>` or `NOT IN` on a nullable column, ask what should happen to the `NULL` rows.
