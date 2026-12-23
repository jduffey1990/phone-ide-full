Rows only come out of a query if something produced them.
Joining tours to bookings produces a row per booking, so a tour-day with no booking never exists to be reported.

`CROSS JOIN days` builds the full grid first: every Denver tour paired with every day, 2 tours times 3 days, 6 rows.
The `LEFT JOIN` then attaches bookings that match both the tour and the day, and leaves the rest of the grid in place with `NULL`s.

`SUM` over only `NULL`s is `NULL`, so `COALESCE(..., 0)` is needed for the empty cells.
`COUNT(b.id)` would give 0 on its own, but this report sums seats.

Union Station History has no bookings in these three days at all, and still gets its three rows.

Rule of thumb: dimensions first (`CROSS JOIN` the axes), facts second (`LEFT JOIN` and aggregate).
