Django compiles `exclude(city="Denver", active=False)` to `WHERE NOT (city = 'Denver' AND active = false)`.
The keyword arguments are ANDed first and the whole group is negated, so only rows matching every condition go.
To drop rows matching either one, chain `.exclude(city="Denver").exclude(active=False)` or write `.exclude(Q(city="Denver") | Q(active=False))`.

The `NULL` case is Django being careful on your behalf.
In SQL, `NOT (city = 'Denver')` is unknown for a `NULL` city, and `WHERE` drops unknown rows, so a raw query would lose Dana.
For a nullable column Django adds the null check inside the negation, `NOT (city = 'Denver' AND city IS NOT NULL)`, so Dana stays, matching what Python's `!=` would do.

Rule of thumb: read `exclude(a, b)` as "not (a and b)", and print `queryset.query` when a negation surprises you.
