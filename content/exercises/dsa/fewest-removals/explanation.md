Flip the question: keep as many intervals as possible, and the answer is everything else.

Sorted by end, the first interval is the one that finishes earliest.
Any optimal selection can swap its first interval for this one without creating an overlap, because this one ends no later.
So taking it is never a mistake, and the same argument repeats for whatever is left after the end of the last interval kept.

Sorting by start is the tempting wrong version: `[1, 100]` starts first, gets kept, and blocks both short intervals, giving 2 instead of 1.
The start time says nothing about how much room an interval uses up; the end time does.

An interval is kept when its start is at or after the last kept end, so touching intervals both stay.

O(n log n) for the sort, then one pass.

Rule of thumb: for "most non-overlapping intervals" (activity selection), sort by end and take greedily.
