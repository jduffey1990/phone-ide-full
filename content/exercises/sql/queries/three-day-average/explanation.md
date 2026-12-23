Every window function sees a frame: the slice of its partition around the current row.
With only `ORDER BY`, the frame is everything from the first row to the current one, so the stub is a cumulative average that only gets smoother.

`ROWS BETWEEN 2 PRECEDING AND CURRENT ROW` sets the frame to at most three physical rows: two back, plus this one.
On June 1 and 2 there are fewer rows behind, and the frame just holds what exists, which is why those averages cover one and two days.

`ROWS` counts rows, so it is only a three-day average because the table has no missing days.
With gaps, use `RANGE BETWEEN INTERVAL '2 days' PRECEDING AND CURRENT ROW` on a real date column in Postgres, or fill the missing days first.
SQLite's `RANGE` offsets need a numeric order key, so there you would order by `julianday(day)` and use `RANGE BETWEEN 2 PRECEDING AND CURRENT ROW`.

Rule of thumb: whenever the word "last N" appears, write the frame out.
