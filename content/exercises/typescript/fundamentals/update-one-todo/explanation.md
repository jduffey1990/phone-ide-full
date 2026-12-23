Think of the state as a tree of references.
Changing one leaf immutably means building a new leaf (`{ ...todo, done: true }`), then a new parent that points to it (`map` gives a new array), then a new `lists` object, then a new root.
Every other pointer in those new nodes is copied as is, so they point at the old, untouched subtrees.
That is structural sharing: the cost is proportional to the depth of the change, not the size of the state.

The payoff is cheap change detection.
React's `memo`, Redux selectors, and Vue's shallow watchers compare `prev === next`; with sharing, "same reference" reliably means "nothing inside changed".
A deep clone breaks that in the other direction: everything is new, so everything re-renders, even though the data is equal.

Rule of thumb: spread along the path to the change, `map` for the array holding it, and leave everything else alone.
Libraries like Immer write exactly this code for you from a mutating-looking draft.
