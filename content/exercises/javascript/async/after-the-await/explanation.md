Calling an async function starts running its body immediately, on the caller's stack, so `step start` logs right after `A`.

At `await null`, the engine wraps `null` in a resolved promise and subscribes the rest of the function to it.
That subscription queues the continuation as a microtask, and `step` returns its (still pending) promise to `snippet`.

`snippet` carries on: `.then` queues a second microtask, behind the first, and `B` logs.
When the stack empties, the microtasks run in queue order: the rest of `step`, then the `.then` callback.

Rule of thumb: `await` always yields, even on a value that is not a promise.
Code after an `await` never runs in the same synchronous stretch as the code before it, which is exactly where race conditions in "simple" async code come from.
