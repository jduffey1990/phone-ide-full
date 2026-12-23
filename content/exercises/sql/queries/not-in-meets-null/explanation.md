`8 NOT IN (2, 1, 6, NULL)` expands to `8 <> 2 AND 8 <> 1 AND 8 <> 6 AND 8 <> NULL`.
The last comparison is unknown, and `true AND unknown` is unknown, so the condition is never true for any product.
One gift-wrap line silently empties the whole result.

`NOT EXISTS` asks a different question: "is there any row with `i.product_id = p.id`?".
For the gift-wrap row that comparison is unknown, which just means "not a match", and the answer is still a clean true or false.

`WHERE i.product_id IS NOT NULL` inside the `NOT IN` also fixes it, but only until someone edits the subquery.
Postgres and SQLite behave identically here; it is the SQL standard.

Rule of thumb: use `NOT EXISTS` for "has no match".
Use `NOT IN` only with a literal list or a column you know is `NOT NULL`.
