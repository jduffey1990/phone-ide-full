A sorted list lets one comparison speak for many elements.
If the middle element is smaller than the target, so is everything to its left, and that whole half can be dropped without being read.

Keep two ends, `lo` and `hi`, around the part of the list that could still hold the target, both inclusive.
Look at the middle.
If it is the target, return its index.
If it is too small, the target can only be to the right, so `lo` becomes `mid + 1`.
If it is too big, `hi` becomes `mid - 1`.
Moving past `mid` each time is what guarantees progress: `mid` has been checked, so it does not belong in the range any more.

The loop runs while `lo <= hi`.
With inclusive ends, `lo == hi` is still a range of one element that has not been checked, so stopping at `lo < hi` misses it.
When `lo` passes `hi` the range is empty and the target is not there.

Each step halves the range: 100,000 elements take at most 17 looks, O(log n), against O(n) for a scan.
Rule of thumb: decide whether your ends are inclusive or exclusive, and make the loop condition and both updates agree with that choice.
