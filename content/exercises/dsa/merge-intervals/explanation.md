In arbitrary order, any interval might overlap any other, which means comparing every pair.
Sort by start and that collapses: an interval can only overlap what came before it, and everything before it has already been folded into the last merged interval.
So each step compares one interval against one: the last entry of the output.

If the interval starts at or before that entry's end, they overlap (or touch), and the entry's end becomes the larger of the two ends.
Otherwise there is a gap, and the interval starts a new entry.

Taking the larger end is the part that is easy to get wrong.
`[2, 3]` sits inside `[1, 10]`, and assigning its end would shrink the merged interval to `[1, 3]`.
It is also why the comparison is against the merged entry and not against the previous input interval: after `[1, 10]` and `[2, 3]`, the interval `[4, 5]` overlaps the entry even though it does not overlap `[2, 3]`.

The output entries are new pairs, so extending one never writes into the caller's intervals.

The sort is O(n log n) and the sweep is O(n).

Rule of thumb: sort intervals by start, then compare each one only with the last thing you kept.
