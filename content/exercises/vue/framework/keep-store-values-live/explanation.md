A Pinia store is a `reactive()` object: a proxy whose `get` trap records who read which key.

`const { count } = cart` runs that trap once, during setup, and stores the number it returned, say `0`, in a plain `const`.
The template then reads the constant, which is not a proxy, so nothing is tracked and nothing ever changes.

`storeToRefs(cart)` returns an object of refs, one per state and getter key, each of which reads `cart[key]` through the proxy whenever its `.value` is read.
Destructuring those is safe: you copy the ref, and the ref still points at the live store.
Actions are plain functions bound to the store, so taking them straight off `cart` is fine, and `storeToRefs` skips them on purpose.

The same trap applies to any `reactive()` object, where `toRefs(state)` is the fix, and to `props` in Vue before 3.5.

Rule of thumb: keep reactive objects whole, or turn their keys into refs before you take them apart.
