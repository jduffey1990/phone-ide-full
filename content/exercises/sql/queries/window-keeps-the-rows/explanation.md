`GROUP BY tour_id` turns each tour's bookings into one output row, so the individual bookings are gone.
`AVG(seats) OVER (PARTITION BY tour_id)` computes the same average over the same rows, but writes the result onto each row instead of replacing them.

Under the hood the engine sorts or hashes rows by the partition key, computes the aggregate per partition, and joins it back to every row in that partition.
Windows run after `WHERE`, `GROUP BY`, and `HAVING`, and before `ORDER BY` and `LIMIT`.

The pre-window way to write this is a join to a grouped subquery, which is more code for the same answer.

Rule of thumb: if you want the detail rows and a group figure side by side, reach for a window, not a `GROUP BY`.
