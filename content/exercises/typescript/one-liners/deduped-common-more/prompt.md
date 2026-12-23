`deduped`: A new array without the repeats, keeping first-seen order: [3, 1, 3, 2, 1] -> [3, 1, 2].

`common`: The values of a that also appear in b, in a's order. Two lines: looking a value up in b must not rescan b each time.

`union`: A NEW set holding everything from both sets. Neither input changes.

`hasDuplicates`: True if any value appears more than once. No loops, no sorting.
