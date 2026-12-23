The last move onto step `n` is either a 1 (from step `n - 1`) or a 2 (from step `n - 2`).
Those two groups do not overlap and together cover everything, so `ways(n) = ways(n - 1) + ways(n - 2)`: the Fibonacci recurrence.

The plain recursive version recomputes the same subproblems again and again; the call tree for `n = 70` has around 10^14 nodes.
Filling a table from the bottom computes each value once, O(n).

Each value only reads the two before it, so the table can shrink to two variables.
One step of the loop slides that window up: the old "here" becomes "below", and the new "here" is their sum.

O(n) time, O(1) space.

Rule of thumb: write the recurrence, fill bottom-up, then keep only the cells the recurrence reads.
