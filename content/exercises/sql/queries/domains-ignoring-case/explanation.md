`GROUP BY` puts two values in the same group only when they compare equal, and by default text is compared character by character.
`'Example.com'` and `'example.com'` are different strings, so without normalizing, example.com shows up as two smaller domains.

`lower(...)` maps every value to one canonical spelling before grouping, so equal domains really are equal.
Because the `GROUP BY` uses the alias, the grouping and the displayed value are the same expression.

Postgres writes the extraction as `split_part(email, '@', 2)`, and it can also index `lower(email)` so lookups by normalized email stay fast.
Watch the dialects: `LIKE` ignores ASCII case in SQLite but not in Postgres, where `ILIKE` does.

Rule of thumb: normalize (case, whitespace, format) in the same expression you group or join on, and ideally once on write.
