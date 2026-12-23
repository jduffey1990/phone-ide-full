A parameter is a local name bound to the caller's object.
`lines = [...]` builds a new list and points the local name at it, and the caller's name still points at the old list, which nothing changed.

`lines[:] = [...]` is a different statement: slice assignment calls `lines.__setitem__(slice(None), new)`, which replaces every element of the existing list object.
The object keeps its identity, so every reference to it sees the new contents.

Rule of thumb: `name = ...` rebinds, `name[...] = ...` and `name.attr = ...` mutate.
Return a new list unless the in-place contract is the point.
