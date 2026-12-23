`GROUP BY email` compares the stored strings exactly, so `'ada@example.com'` and `' Ada@Example.com'` land in different groups and nothing looks duplicated.
Grouping on `lower(trim(email))` compares what a person would compare, and the copies fall into one group.

`GROUP BY` also treats every `NULL` as the same value, so Linus and Dana would form a group of two and show up as a "duplicate" `NULL` email.
`WHERE email IS NOT NULL` removes them before grouping.

The expression is repeated in `GROUP BY` because the alias reuses the name `email`: there, Postgres resolves an ambiguous name to the input column, not the alias.
In Postgres, the lasting fix is a unique index on `lower(email)`, or the `citext` type, plus trimming on write.

Rule of thumb: find duplicates by grouping on the normalized key you wish the column had been unique on.
