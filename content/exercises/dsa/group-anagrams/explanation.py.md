`sorted(word)` returns a list, and a list cannot be a dict key because it is mutable.
Join it back into a string, or use a tuple.
`collections.defaultdict(list)` creates the empty bucket the first time a key is touched, so there is no "is it there yet" branch.
