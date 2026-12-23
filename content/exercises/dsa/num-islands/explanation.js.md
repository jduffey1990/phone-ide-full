`grid[0]` is `undefined` for an empty grid, so read the column count with `grid[0]?.length ?? 0` before looping.
Use `push` and `pop` for the pending cells: `shift` is O(n) and turns one large island quadratic.
