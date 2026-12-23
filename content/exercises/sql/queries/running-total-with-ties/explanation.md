When `OVER` has an `ORDER BY` and no frame, the frame defaults to `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`.
`RANGE` works in values, not rows: "current row" means the current row and every peer that has the same `tour_date`.
So bookings 1 and 2, both on June 1, each see both rows, and both report 3.

Two fixes, both correct here:

- Make the order total: `ORDER BY tour_date, id` leaves no peers, so each row is its own range.
- Count rows instead of values: `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`. Without a tie-breaker, though, which tied row comes first is up to the engine.

Postgres and SQLite share this default; it is the SQL standard.

Rule of thumb: a running total wants a total order in `OVER`, and an explicit `ROWS` frame when you want to be unmistakable.
