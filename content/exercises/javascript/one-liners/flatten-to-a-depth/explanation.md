`flat(depth)` walks the array and, for each element that is an array, recurses with `depth - 1` while depth is above zero; otherwise it copies the element as is.
`Infinity - 1` is still `Infinity`, so that depth never runs out.
Holes are dropped along the way.

`[].concat(...items)` spreads one level into `concat`, which itself unwraps arrays one level, so it is stuck at depth 1.
It also spreads every item as a separate argument, which can blow the call stack on a list of a few hundred thousand.

Rule of thumb: `flat(depth)` for nested arrays, and `flatMap` when each item maps to zero or more items.
