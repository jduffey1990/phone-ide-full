Walk the items in order and make one decision per item: leave it out, or put it in.
Each path from the root to depth n is one subset, and there are 2 to the n such paths.

The chosen items live in a single list shared by the whole search.
Going down the "in" branch appends, coming back up pops, so at every leaf that list holds exactly the decisions on the current path.
That is backtracking: one mutable path, undone on the way out, instead of a new list per call.

Copying the path at the leaf is essential.
Recording the path itself would put the same list object into the result 2 to the n times, and after the search it is empty, so every subset reads as empty.

O(n * 2^n) time (copying each subset), O(n) stack depth.
The iterative version starts from just the empty subset and, for each item, adds a copy of every subset so far with that item appended.

Rule of thumb: in backtracking, append to the path, recurse, pop, and copy the path when you record it.
