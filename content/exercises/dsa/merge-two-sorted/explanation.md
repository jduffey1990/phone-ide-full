Without a placeholder, the first step is special: the result has no head yet, so the code has to pick the smaller of the two heads separately before the loop.

The placeholder is a throwaway node that the result hangs off.
A `tail` reference always points at the last node of the result, starting at the placeholder.
Every step is the same: attach the smaller head after `tail`, advance that list, advance `tail`.
When one list runs out, the other is already sorted, so one assignment attaches all of it.
The real head is whatever follows the placeholder, which is nothing at all when both lists were empty.

Taking from `a` when the values are equal makes the merge stable; merge sort depends on that.

O(n + m) time, O(1) extra space, no node copied.
A recursive merge is shorter but uses a stack frame per node and fails on long lists.

Rule of thumb: when building a linked list, start from a dummy head and return the node after it.
