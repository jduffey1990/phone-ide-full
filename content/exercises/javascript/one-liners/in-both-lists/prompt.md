`inBoth(a, b)` returns the items that appear in both lists, each once, in the order they first appear in `a`.

`inBoth([3, 1, 3, 2], [2, 3, 5])` is `[3, 2]`.

Lists can be long: checking `b` for each item should not mean scanning `b`.
