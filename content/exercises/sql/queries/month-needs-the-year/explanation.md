`strftime('%m', ...)` extracts just the month number, so January 2025 and January 2026 both become `'01'` and `GROUP BY` puts them in one bucket.
December 2025 also sorts after February 2026, since `'12'` comes after `'02'`.

`'%Y-%m'` keeps the year, gives one bucket per calendar month, and sorts correctly as text.

In Postgres the usual form is `date_trunc('month', ordered_at)`, which returns a timestamp at the first instant of the month, or `to_char(ordered_at, 'YYYY-MM')` for a label.
`EXTRACT(MONTH FROM ...)` has the same trap as `'%m'`.

Rule of thumb: bucket time by truncating it, not by extracting a part of it, unless you really mean "every January ever".
