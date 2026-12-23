`cart(state, action)` is a reducer: it returns the next cart state for an action, and must never change the state it is given.
This one changes the state in place, so a watcher comparing the old cart with the new one sees no difference.

Rewrite the `setQty` case so it returns a new state and leaves the old one exactly as it was.
Items that did not change must stay the very same objects, so list rows keyed on them can skip re-rendering.

```js
cart({ items: [{ id: 1, qty: 1 }, { id: 2, qty: 1 }], coupon: null },
     { type: "setQty", id: 2, qty: 3 })
// { items: [{ id: 1, qty: 1 }, { id: 2, qty: 3 }], coupon: null }
```
