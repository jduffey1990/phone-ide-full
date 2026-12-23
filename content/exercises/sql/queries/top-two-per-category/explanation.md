The logical order of a query is `FROM`, `WHERE`, `GROUP BY`, `HAVING`, window functions, `SELECT`, `ORDER BY`, `LIMIT`.
Window values do not exist yet when `WHERE` runs, so `WHERE ROW_NUMBER() OVER (...) <= 2` is an error.
Compute the rank in a CTE or subquery, and filter on it one level out.

`PARTITION BY category` restarts the numbering in each category.
The choice of function is the spec:

- `ROW_NUMBER` with `name` as a tie-breaker gives exactly two rows per category: Camp Stove beats Water Filter at $42.
- `RANK` would give both $42 products rank 2 and return three Gear rows.

A plain `LIMIT 2` is two rows for the whole query, not per category.

Postgres also has `DISTINCT ON (category)` for top-1 per group, and a `LATERAL` join with `LIMIT` for top-N, which can use an index on `(category, price_cents DESC)`.

Rule of thumb: rank in an inner query, filter in the outer one, and add a tie-breaker until the order is total.
