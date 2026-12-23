The inner query mentions `p.category`, a column of the outer query.
That makes it correlated: conceptually it runs once per outer row, with `p` bound to that row, and returns that category's average.
The Books average is 1900, so the $20 Trail Guide qualifies even though it is cheap next to the gear.

Without the `WHERE q.category = p.category` line the subquery is the overall average, computed once, and the question changes to "above the store average".

Engines usually rewrite this into a join against a grouped subquery, so "once per row" is the meaning, not necessarily the plan.
`AVG(price_cents) OVER (PARTITION BY category)` in a CTE is the other common way to write it.

Rule of thumb: when a row must be compared with its own group, either correlate on the group key or compute the group value with a window.
