Python raises `RecursionError` at about 1,000 nested calls by default, so a recursive flood fails long before 40,000 cells.
A plain list is a fine stack (`append` and `pop` are O(1)); for a queue use `collections.deque`, because `list.pop(0)` shifts every remaining item.
A set of `(row, col)` tuples works as the visited mark and leaves the caller's grid untouched.
