`sort` calls the comparator on pairs and only looks at the sign of the result.
The reduce starts at `0` (a tie) and asks each key in order; `order || compare(...)` keeps the first non-zero answer and only consults the next key while everything so far ties.

The tempting alternative, sorting once per key, works only in reverse: stable sort by the least important key first, then by the most important.
Sorting by `last` and then by `first` leaves the list ordered by `first`.

Rule of thumb: one comparator, keys in priority order, `||` to fall through ties.
