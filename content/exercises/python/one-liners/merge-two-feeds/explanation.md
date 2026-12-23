`zip(a, b)` yields pairs until the shorter list runs out.
The comprehension's two `for` clauses run like nested loops, so each pair is unpacked into its two items in order.

What zip dropped is exactly `a[len(b):]` or `b[len(a):]`.
For the shorter list that slice starts at or past its own end, and a slice start past the end gives `[]` instead of raising.
So both slices are always safe to add and at most one is non-empty.

Rule of thumb: when zip truncates, the slices at the other list's length recover the tail.
