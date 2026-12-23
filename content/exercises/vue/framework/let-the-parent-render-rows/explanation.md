The parent's slot content does not render in the parent.
It compiles to a function, roughly `default: ({ item, index }) => [text(...)]`, that travels to the child with the vnode.

Each `<slot :item="item" :index="index">` in the child compiles to a call of that function with `{ item, index }`, once per row.
The returned vnodes go into the `<li>`.
If the parent passed no slot, the child renders the content between the slot tags instead: the fallback.

So the content is written in the parent's scope, with access to the parent's data, but called by the child, which supplies its own data as arguments.
Because the function runs during the child's render, a re-sort re-renders the rows without the parent rendering at all.

`[...props.items]` copies before sorting because `sort` works in place and would reorder the parent's array.

Rule of thumb: when a component owns behavior and the caller owns markup, the boundary is a scoped slot.
