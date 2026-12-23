`CASE WHEN status = 'paid' THEN 1 END` is `1` for a paid order and `NULL` for anything else, because a `CASE` with no `ELSE` falls through to `NULL`.
`COUNT` skips `NULL`, so it counts only the paid rows.
Each column filters independently, so one scan of `orders` fills every column.

The classic slip is `ELSE 0`: `COUNT` counts zeros too, so every column becomes the total order count.
With `ELSE 0` you want `SUM`, not `COUNT`.

Postgres and SQLite (3.30 and later) also accept `COUNT(*) FILTER (WHERE status = 'paid')`, which says the same thing more plainly.

Rule of thumb: `COUNT(CASE WHEN cond THEN 1 END)` or `SUM(CASE WHEN cond THEN 1 ELSE 0 END)`, never `COUNT` with an `ELSE 0`.
