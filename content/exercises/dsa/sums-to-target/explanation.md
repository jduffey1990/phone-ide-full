Without a start index, the search at each level tries every candidate, so it builds `2, 2, 3`, then `2, 3, 2`, then `3, 2, 2`: one combination, three times.

The fix is to only ever choose candidates at or after the one chosen last.
The recursive call receives the current index, not the next one, because the same candidate may repeat; but nothing can go back to an earlier candidate.
Every combination now has exactly one path to it, the one that picks its items in candidate order.

Sorting the candidates first allows an early exit: once a candidate is larger than what remains, every later one is too, so the whole rest of the loop is pruned.

Exponential in the worst case, as any listing of combinations must be; the pruning keeps it fast in practice.

Rule of thumb: for combinations (order does not matter), recurse with a start index; pass the same index to allow reuse, the next one to forbid it.
