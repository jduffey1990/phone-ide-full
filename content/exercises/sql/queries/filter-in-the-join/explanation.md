A `LEFT JOIN` runs in two steps: find the matching right rows for each left row, then, for a left row with no match, emit it once with `NULL` in every right column.
`ON` is part of the first step, so `o.status = 'paid'` in `ON` just means "only paid orders count as a match".
Grace's refunded order fails it, she has no match, and she comes out once with `o.id` `NULL`, which `COUNT(o.id)` counts as `0`.

`WHERE` runs after the join is finished.
Put `o.status = 'paid'` there and it is tested against Grace's `NULL` row and Dana's `NULL` row: `NULL = 'paid'` is unknown, so both rows are dropped.
The query is now an inner join wearing a `LEFT JOIN` costume.

Rule of thumb: with an outer join, conditions about the optional table go in `ON`; conditions about the preserved table go in `WHERE`.
