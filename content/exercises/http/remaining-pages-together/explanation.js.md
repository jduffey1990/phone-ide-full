A `for` loop that starts at `pageSize`, steps by `pageSize`, and runs while the offset is below `count` builds the remaining offsets with no rounding.
`Promise.all` resolves with the pages in argument order regardless of finish order, so flattening `[first, ...rest]` gives the names in order.
