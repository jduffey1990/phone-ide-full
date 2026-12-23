`LAG(x)` returns `x` from the row just before the current one, in the window's order, or `NULL` when there is none.
`PARTITION BY guest` makes each guest's bookings a separate list, so "just before" never crosses from one guest into another.
Without it, booking 2 (Ken) would report booking 1's date, which was Ada's.

The window's order and the query's final `ORDER BY` are independent.
The window walks each guest's bookings by date; the output is then sorted by `id`.

`LAG(x, 2)` looks two rows back, and `LAG(x, 1, default)` replaces the `NULL` at the edge.
`LEAD` looks forward.

Rule of thumb: every `LAG` or `LEAD` needs an answer to "previous within what?", and that answer is the `PARTITION BY`.
