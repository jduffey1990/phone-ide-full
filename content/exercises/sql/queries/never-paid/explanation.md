This is an anti-join: keep the left rows that have no partner on the right.

The `LEFT JOIN` with `o.status = 'paid'` in `ON` gives every customer either their paid orders or one row of `NULL`s.
`WHERE o.id IS NULL` then keeps only the `NULL` rows, which are exactly the customers with no paid order.
Test the right table's primary key: it can only be `NULL` when there was no match.

`WHERE o.status <> 'paid'` asks a different question, "has some order that is not paid", and it misses Dana, who has no orders to compare.
`NOT EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.id AND o.status = 'paid')` is the same anti-join written as a subquery, and Postgres plans both the same way.

Rule of thumb: "has no X" is `LEFT JOIN X ... WHERE X.id IS NULL` or `NOT EXISTS`, never a `<>` on X.
