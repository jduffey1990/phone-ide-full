Each half of the `INTERSECT` is an ordinary query: customers with a February order, then customers with a March order.
`INTERSECT` keeps the rows that appear in both, and like `UNION` it removes duplicates, so Linus's two March orders do not matter and each customer appears once.

`WHERE` on a joined order row cannot ask for both months, because one order row has one date.
That is the same shape as "tagged with both": a condition spanning two rows of the same entity.
`GROUP BY c.id HAVING COUNT(DISTINCT month) = 2` over the two months is the other way to write it, and it scales better to N months.

`ORDER BY 1` sorts the combined result by its first column; a set operation's `ORDER BY` can only name output columns.

Rule of thumb: when the question is "in both", reach for `INTERSECT` for two sets, or group-and-count for many.
