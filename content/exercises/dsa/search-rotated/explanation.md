Plain binary search compares the target with the middle and knows which way to go, because the whole range is sorted.
After a rotation that comparison alone is not enough: a target smaller than the middle might be to the left, or it might be past the drop on the right.

What survives the rotation is this: the list has only one drop, so it cannot be in both halves.
Cut the range at the middle and at least one half is an ordinary sorted run.
You can tell which by its ends: if the left end is not bigger than the middle, the left half has no drop in it.

A sorted half is one you can reason about exactly.
The target is inside it only if it lies between that half's two end values.
If it does, search that half.
If it does not, the target can only be in the other half, drop and all, and the next step will cut that half again.

So each step is: find the sorted half, do a range check on it, keep one side.
The range check never has to understand the messy half.

Two details bite.
When the range is down to two elements, the left end and the middle are the same element, so the "left half is sorted" test must use less-than-or-equal.
And the range check has to include the far end of the sorted half while leaving out the middle, which has already been compared.

O(log n), the same as an ordinary binary search.
Rule of thumb: when the data is only partly ordered, find the part that is ordered and decide from that.
