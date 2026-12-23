A rotated sorted list is two rising runs with one drop between them, and the minimum is the element right after the drop.
Every element of the first run is bigger than every element of the second.
There is no target to compare against, so the search needs a fixed reference to tell the two runs apart: the right end of the current range.

Look at the middle element.
If it is bigger than the right end, the middle is in the first run and the drop is somewhere to its right.
The minimum is strictly after the middle, so `lo` becomes `mid + 1`.
Otherwise the stretch from the middle to the right end rises without a drop, so the minimum is the middle itself or something to its left.
The middle is still a candidate: `hi` becomes `mid`, not `mid - 1`.

The loop runs while `lo < hi` and ends with one element, the minimum.

Why the right end and not the left?
Comparing with the left end cannot tell a list that is not rotated from one whose drop is to the right of the middle: in both, the middle is bigger than the left end.
The right end gives a different answer in those two cases, so it needs no special handling.

O(log n) looks.
Rule of thumb: binary search does not need a target, only a test at the midpoint that says which half the answer is in.
