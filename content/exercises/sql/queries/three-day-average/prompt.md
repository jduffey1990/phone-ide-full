`daily_revenue` has one row per day, with no gaps.

For each day, show the average revenue of that day and the two days before it.
The first two days average over however many days exist so far.

Columns: `day`, `avg_3d`, ordered by `day`.

| day | avg_3d |
| --- | --- |
| 2026-06-01 | 100 |
| 2026-06-02 | 150 |
| 2026-06-03 | 300 |
| ... | ... |

Tables:

- `daily_revenue(day, revenue_cents)`
