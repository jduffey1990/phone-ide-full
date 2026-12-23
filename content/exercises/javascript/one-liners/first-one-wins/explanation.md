`new Map(entries)` calls `set` once per entry, in order.
When a key is already present, `set` overwrites the value in place; the entry keeps the slot it got when the key was first inserted.
So the result is in first-seen order but holds the last-seen item, which looks right until the duplicates differ.

The Set version walks once and keeps an item only when its key has not been seen.
`seen.add(k)` returns the Set, which is truthy, so `!seen.has(k) && seen.add(k)` both records the key and keeps the item.

Rule of thumb: a Map built from a list means "last wins".
When first should win, filter with a Set of seen keys.
