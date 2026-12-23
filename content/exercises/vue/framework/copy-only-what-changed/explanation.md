`state.items.map(...)` builds a new array but returns the untouched items as they are: the same references, no copying.
Only the changed item is spread into a new object, and `{ ...state, items }` makes a new top-level object that shares `coupon` with the old one.
So the cost is one new object per level on the path to the change, not a deep copy.

Anything that compares by reference now works for free.
`next !== state` says something changed, `next.items[0] === state.items[0]` says that row did not, and the old state is still a correct snapshot for undo or a devtools timeline.

A `structuredClone` of everything would also leave the old state alone, but every item would get a new identity and every row would look changed.

In Vue the state is usually mutated through a reactive proxy instead, and that is fine there: the proxy records the write.
The trap is comparing old and new after an in-place change: `watch(() => store.items, ...)` does not fire when one item's `qty` changes, and with `deep: true` it fires but `next` and `prev` are the same array.

Rule of thumb: either mutate through a reactive proxy, or replace along the path, never mutate a plain object someone else holds.
