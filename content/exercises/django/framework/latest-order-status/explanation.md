The queryset becomes a scalar subquery in the `SELECT` list:

```sql
SELECT customer.*,
  (SELECT u0.status FROM "order" u0
   WHERE u0.customer_id = customer.id
   ORDER BY u0.ordered_at DESC, u0.id DESC
   LIMIT 1) AS last_status
FROM customer;
```

`OuterRef("pk")` is the correlation: it refers to the row of the outer query, so the subquery is evaluated per customer.
`.values("status")` narrows it to one column and `[:1]` adds `LIMIT 1`, and both are required: a scalar subquery must return at most one row of one column, or PostgreSQL raises "more than one row returned by a subquery".
A customer with no orders gets `NULL` from the empty subquery, which arrives as `None`.

`Max("orders__ordered_at")` would give the date, not the status, and joining to fetch the status brings back the row multiplication.
An index on `(customer_id, ordered_at DESC, id DESC)` makes each lookup one index probe.

Rule of thumb: one value from the latest child row is `Subquery` with `OuterRef`, ordered, sliced to one.
