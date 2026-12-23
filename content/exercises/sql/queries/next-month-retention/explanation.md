The `LEFT JOIN` gives each user one row per matching activity row.
If activity is raw events, Ada's three June events make three rows, and `COUNT(a.user_id)` counts her three times.
`active_months` collapses events to one row per user and month first, so each user matches at most once and `COUNT` counts users.

The next month is computed from the start of the signup month.
SQLite's `date('2026-05-31', '+1 month')` is `2026-07-01`, because June 31 does not exist and SQLite rolls the overflow forward.
Ken, who signed up on May 31, would be checked against July and lost.
Going to `'start of month'` first makes the arithmetic always land in the right month.
Postgres clamps instead (`date '2026-05-31' + interval '1 month'` is June 30), but `date_trunc('month', d) + interval '1 month'` is still the clear way to say it.

Rule of thumb: reduce activity to (user, period) before counting people, and do month arithmetic from the first of the month.
