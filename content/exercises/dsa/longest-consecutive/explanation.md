Put every value in a set so "is x present?" is a constant-time question.
From any value you could then count upward: is x + 1 there, x + 2, and so on.
Done from every value, that recounts the same run once per member, which is quadratic on one long run.

The fix is to count only from the start of a run.
A value x starts a run exactly when x - 1 is not in the set.
Every other value is in the middle of some run that will be counted from its own start, so skip it.

Now each run is walked once, from its first value to its last.
The inner loop looks nested, but across the whole input it advances at most n times in total, so the work is O(n) time and O(n) space.

Sorting first also works and is simpler to reason about, at O(n log n).

Rule of thumb: when a scan would repeat from every element, find the test that says "this element is where the work begins" and skip the rest.
