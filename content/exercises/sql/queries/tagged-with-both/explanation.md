After the joins there is one row per (tour, tag) pair.
`WHERE g.name = 'family' AND g.name = 'outdoor'` is tested against each of those rows on its own, and no single row has two names, so it returns nothing.
`IN ('family', 'outdoor')` goes the other way and keeps any tour with either tag.

The fix is to move the question up a level.
Filter to the two tags you care about, group by tour, and keep the groups that still have both rows: `HAVING COUNT(*) = 2`.
The primary key on `tour_tags` guarantees a tour cannot have the same tag twice; without that guarantee, use `COUNT(DISTINCT g.name)`.

This pattern is called relational division, and it generalizes: `IN (...)` with N tags and `HAVING COUNT(DISTINCT ...) = N`.

Rule of thumb: when a condition spans several rows of the same entity, group by the entity and test the group.
