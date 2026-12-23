`sort` with no argument compares as strings, so `[10, 4, 3]` sorts to `[10, 3, 4]`.
The early exit then stops at 10 and never reaches 3 or 4.
Sort with a comparator that subtracts.
