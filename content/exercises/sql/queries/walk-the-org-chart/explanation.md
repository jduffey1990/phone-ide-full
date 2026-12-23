A recursive CTE has two halves joined by `UNION ALL`.
The anchor runs once and produces the first level: Omar's direct reports.
The recursive half is then run against only the rows the previous step produced, joining each to the guides whose `manager_id` points at it, which yields the next level down.
That repeats, feeding each new level back in, until a step produces no rows.

`depth` is carried along and incremented, so each row knows how far it is from the anchor.

A cycle in the data (A manages B, B manages A) would recurse forever.
Postgres 14 and later has a `CYCLE` clause for that; a portable guard is a depth limit, `WHERE t.depth < 20`, in the recursive half.
Use `UNION` instead of `UNION ALL` and repeated rows stop the recursion, which also ends a pure cycle.

Rule of thumb: anchor is the starting set, recursive half is "one step from what I just found", and the join always goes through the CTE's own name.
