`GROUP BY tour_date` makes one group per date that appears in `bookings`.
June 4 has no bookings, so no row has that date, so no group exists to report a zero.

The recursive CTE builds the calendar first: the anchor is the start date, and each step adds one day until the end date.
Then the calendar is the preserved side of a `LEFT JOIN`, so every day survives, and `COUNT(b.id)` is 0 where nothing matched.

In Postgres, skip the recursion: `SELECT generate_series(date '2026-06-01', date '2026-06-07', interval '1 day')::date`.
SQLite's `date(day, '+1 day')` does the step here; Postgres would write `day + 1` on a `date`.

Rule of thumb: for any report with a time axis, generate the axis, then left join the facts onto it.
