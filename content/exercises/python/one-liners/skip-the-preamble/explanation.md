`dropwhile(pred, it)` calls `pred` on items until it first returns false.
From that item on it yields everything and never calls `pred` again.
A filter or comprehension tests every item, so it would also drop `'# keep'`.

Its mirror, `takewhile`, yields items until the predicate first fails and then stops reading.

Rule of thumb: "skip the header" is `dropwhile`, "read until the blank line" is `takewhile`.
