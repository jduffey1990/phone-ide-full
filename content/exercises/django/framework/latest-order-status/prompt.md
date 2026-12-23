Annotate every customer with `last_status`: the status of their most recent order, or `None` if they never ordered.

Two orders can share the same `ordered_at`. Break the tie with the higher id.
One query.

Hint: the `latest` subquery in `customers_with_last_status` has four things to settle: which orders, in which order, which column, and how many rows.
