`new Map(pairs)` calls `set` for each `[key, value]` pair in order, so building the map from the changes is the whole coalescing step.

A plain object looks like it would do the same, but objects order their keys by a fixed rule: integer-like keys (`"2"`, `"10"`) first in ascending numeric order, then other strings in insertion order.
Ids that happen to be numbers silently get re-sorted, and `"10"` lands after `"2"`.
`Map` keys are ordered by insertion only, whatever they look like.
