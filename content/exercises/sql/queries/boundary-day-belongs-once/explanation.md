A join condition does not have to be an equality.
For each booking, the engine keeps every season row where the predicate is true, so the predicate alone decides how many seasons a booking gets.

`BETWEEN starts_on AND ends_on` is inclusive at both ends.
June 1 is `ends_on` for Spring and `starts_on` for Summer, so bookings on that day match both and come out twice.
`starts_on <= x AND x < ends_on` is inclusive at the start and exclusive at the end, and adjacent periods built that way tile the calendar with no overlap and no gap.

ISO date strings compare correctly as text, which is why this works in SQLite; in Postgres, use real `date` columns and the same predicate.
Postgres also has range types (`daterange`, default `[)`) with an exclusion constraint that can stop overlapping seasons from being inserted at all.

Rule of thumb: store and query periods as half-open, `[start, end)`.
