`A EXCEPT B` returns the distinct rows of `A` that do not appear in `B`.
For set operations, two rows match when every column is "not distinct", a comparison where `NULL` matches `NULL` and never makes the answer unknown.
So Linus's missing email is just one more row in `B` that matches nothing, and River appears once even though she signed up twice.

The same question with `NOT IN (SELECT email FROM customers)` returns nothing at all, because that list contains a `NULL`.
`NOT EXISTS` is safe from the `NULL`, but keeps both River rows unless you add `DISTINCT`.

The `ORDER BY` at the end sorts the result of the whole `EXCEPT`, not the second query.
Postgres also has `EXCEPT ALL`, which subtracts row counts instead of deduplicating; SQLite does not.

Rule of thumb: "in this list but not that one", on whole values, is `EXCEPT`.
