Because the input is sorted and disjoint, one scan classifies every interval:

1. It ends before the new interval starts: entirely before. Copy it.
2. It starts at or before the new interval's end (and is not in run 1): it overlaps or touches. Grow the new interval to cover it.
3. Everything left starts after the grown interval ends. Copy the rest.

The middle run is where the work happens: taking the smaller start and the larger end absorbs each overlapping interval, so `[4, 8]` grows to `[3, 10]` as it meets `[3, 5]`, `[6, 7]`, and `[8, 10]`.
Run 1 uses a strict comparison (ends before the start) and run 2 an inclusive one (starts at or before the end), which is exactly what makes touching intervals merge.

Appending and re-sorting would also work, in O(n log n), and needs the general merge afterwards.
The three-run scan is O(n) time and does one comparison per interval.

Rule of thumb: when the input is already sorted, look for a single pass that splits it into before, during, and after.
