Code between two `await`s runs to completion, so reading and then updating `this.nextSlot` is atomic without a lock.
Starting `nextSlot` at `-Infinity` makes the first caller's `Math.max` pick `now` with no special case.
`performance.now()` is the monotonic clock to pass in production; `Date.now()` follows the wall clock.
