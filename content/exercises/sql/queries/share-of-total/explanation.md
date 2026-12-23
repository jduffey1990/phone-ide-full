Window functions run after `GROUP BY`, over the grouped rows.
By then there is one row per category, and the inner `SUM(...)` is that category's revenue.
`SUM(...) OVER ()` with an empty window adds that value across every row of the result, so the outer `SUM(SUM(...)) OVER ()` is the grand total, repeated on each row.

Then the division.
Both sums are integers, and integer divided by integer is integer division in both SQLite and Postgres: 15700 * 100 / 25150 is 62, not 62.4.
Starting with `100.0` makes the whole expression decimal before the division happens.
In Postgres `100.0` is `numeric`, which is also what its two-argument `ROUND` needs.

Rule of thumb: a percentage of the total is one grouped query plus `SUM(...) OVER ()`, and the first number in the expression should be a decimal.
