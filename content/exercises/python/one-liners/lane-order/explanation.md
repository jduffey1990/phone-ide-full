`range(len(times))` is the list of positions `0, 1, 2`.
Sorting those positions with `key=lambda lane: times[lane]` compares the times but moves the positions, so the result says where each value came from.
This is what NumPy calls `argsort`.
`times.__getitem__` is an equivalent key without the lambda.

The common wrong turn, `[times.index(t) for t in sorted(times)]`, returns the first lane twice on a tie, and is O(n squared).

Rule of thumb: when you need where things are rather than what they are, sort the indexes.
