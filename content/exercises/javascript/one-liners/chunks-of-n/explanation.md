`Math.ceil(length / size)` is the number of chunks: 5 items in twos is 2.5, so 3 chunks, and 0 items is 0 chunks, not one empty chunk.

`Array.from({ length }, fn)` calls `fn` with each index, and `slice(start, end)` clamps an `end` past the array to its length, so the last chunk comes out short with no special case.

Rule of thumb: compute positions from the index instead of carrying a cursor through a loop; there is nothing to get off by one.
