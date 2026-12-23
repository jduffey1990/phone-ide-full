`watch(query, cb)` has one explicit source, `query`.
Its callback is lazy, so it does not run until `query` first changes, which is why the list starts empty.
And whatever the callback reads, `products` included, is not tracked, so a `push` never reruns it.

`computed` tracks whatever its getter reads on each run.
Here that is `query`, plus the array's length and every index that `filter` visits through the reactive proxy, so typing and adding both mark it stale.
It is also lazy and cached: nothing runs until the template reads `visible`, and a re-render without changes reuses the last array.

`watch` is for side effects with explicit sources: saving, fetching, logging.
`watchEffect` is a side effect with automatic tracking, like a computed that returns nothing.
`{ immediate: true }` plus a `products` source would patch the stub, but it is still two pieces of state that can drift.

Rule of thumb: if you are assigning to a ref inside a watcher, and the value is a pure function of other state, it should be a computed.
