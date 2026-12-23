Arguments are evaluated once, before the call.
`new Array(cols).fill(0)` allocates one row, and `fill` copies the reference to that one row into every slot.
All the rows point at the same array in memory, so writing `g[0][0]` writes into the only row there is.

`Array.from({ length: rows }, () => ...)` calls the arrow once per row, allocating a new array each time.
Filling the inner row with `0` is fine because numbers are values, not references.

Rule of thumb: `fill` only with primitives.
For objects and arrays, use a factory callback.
