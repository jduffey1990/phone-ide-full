A window starting at `i` covers `i` through `i + k - 1`, so the last valid start is `len - k`, and there are `len - k + 1` starts.
`range` with a stop at or below zero yields nothing, so a too-big `k` falls out as `[]` with no check.
Iterating `range(len(readings))` instead also produces windows near the end, which the slice silently shortens instead of rejecting.

This is O(n * k).
For large windows keep a running total and add the new reading while subtracting the one that left.

Rule of thumb: count the windows before writing the loop.
