In a call, `*rows` expands the list into separate positional arguments: `zip(*[[1, 2, 3], [4, 5, 6]])` is `zip([1, 2, 3], [4, 5, 6])`.
`zip` then yields the first item of each argument as a tuple, then the second of each, which are the columns.
With no rows, `zip()` gets no arguments and yields nothing.

Ragged rows are cut to the shortest row, the same truncation as any `zip`.

Rule of thumb: `zip(*matrix)` transposes, and `zip(*pairs)` unzips.
