`LAST_VALUE` returns the value from the last row of the frame, not of the partition.
With an `ORDER BY` and no frame clause, the frame is "from the start of the partition up to the current row" (and its peers).
So for the Headlamp, the frame ends at the Headlamp, and the last value is the Headlamp.

`ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING` widens the frame to the whole partition, so the last row is really the most expensive one.

`FIRST_VALUE(name) OVER (PARTITION BY category ORDER BY price_cents DESC)` avoids the trap, because the first row is always inside the default frame.
`NTH_VALUE` has the same trap as `LAST_VALUE`.

Rule of thumb: `FIRST_VALUE` is safe by default; `LAST_VALUE` and `NTH_VALUE` need an explicit frame.
