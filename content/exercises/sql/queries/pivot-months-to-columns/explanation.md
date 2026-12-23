A pivot turns values of one column (the month) into separate output columns.
SQL has no general `PIVOT` in Postgres or SQLite, so you write one aggregate per output column.
Each `CASE` passes through the shipping for its own month and a 0 for every other row, and `SUM` adds them up within the customer's group.

The `ELSE 0` is what makes empty cells 0.
Without it, a month with no rows for that customer sums only `NULL`s, and `SUM` of nothing is `NULL`, not 0.
Dana, who never ordered, has a single all-`NULL` row from the `LEFT JOIN`; with `ELSE 0` that row contributes 0 to each column.

Postgres can also write `COALESCE(SUM(o.shipping_cents) FILTER (WHERE ...), 0)`, and the `tablefunc` extension has `crosstab` for dynamic columns.

Rule of thumb: pivot with `SUM(CASE WHEN key = X THEN value ELSE 0 END)`, one line per column, and decide whether empty means 0 or unknown.
