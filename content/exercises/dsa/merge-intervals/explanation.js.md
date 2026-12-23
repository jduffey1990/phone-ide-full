`sort` and `toSorted` with no argument compare elements as strings, so `[10, 12]` sorts before `[9, 10]`.
Pass a comparator that subtracts the starts.

`sort` reorders the array it is called on, which here is the caller's input.
`toSorted`, or sorting a copy, leaves it alone.
