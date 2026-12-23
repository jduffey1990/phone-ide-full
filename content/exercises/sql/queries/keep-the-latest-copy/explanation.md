`ROW_NUMBER() OVER (PARTITION BY external_id ORDER BY updated_at DESC, id DESC)` sorts each contact's rows newest first and numbers them 1, 2, 3.
Row 1 is the survivor, and because `ROW_NUMBER` never repeats a number, there is exactly one per key even when timestamps tie.
The `id DESC` tie-breaker is what makes the choice deliberate: without it, which of Ken's two 08:00 rows wins is up to the engine and can change between runs.

`MAX(updated_at)` with `GROUP BY external_id` finds the right time but not the row it came from.
SQLite happens to fill a bare `email` column from the max row, which hides the problem until there is a tie; Postgres rejects the query.

Postgres also offers `SELECT DISTINCT ON (external_id) ... ORDER BY external_id, updated_at DESC, id DESC`, which says the same thing in one level.

Rule of thumb: dedupe with `ROW_NUMBER` and keep `rn = 1`, and keep adding tie-breakers until the order is total.
