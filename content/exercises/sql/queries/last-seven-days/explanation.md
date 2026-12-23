Seven days ending on June 7, inclusive, are June 1 through June 7.
`date('2026-06-07', '-7 days')` is May 31, and `>=` that date gives eight days.

Either subtract six and use `>=`, or subtract seven and use `>`, as the solution does.
The second form reads as "strictly after the day a week ago", which is easier to check at a glance.
The upper bound matters too: the June 8 booking is in the table but not in the window.

In Postgres: `tour_date > date '2026-06-07' - 7 AND tour_date <= date '2026-06-07'`, or with `current_date` in a live report.
For timestamps rather than dates, go back to the half-open form: `>= day_start AND < next_day_start`.

Rule of thumb: when a window is "N days including today", write out the first and last day for one example before writing the condition.
