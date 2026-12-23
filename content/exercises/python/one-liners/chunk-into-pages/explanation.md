`range(0, len(items), size)` yields 0, size, 2 * size and so on, stopping before `len(items)`, so it yields exactly one start per page and none for an empty list.
`items[i:i + size]` builds a new list from those positions, and when `i + size` is past the end the slice stops at the end instead of raising.
That is what makes the short last page free.

Rule of thumb: stepped `range` for the starts, slice for the pieces.
On Python 3.12+ `itertools.batched` does the same lazily and yields tuples.
