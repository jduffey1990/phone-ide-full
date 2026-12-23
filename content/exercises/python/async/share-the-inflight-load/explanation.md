The stampede happens because each caller starts its own coroutine, and the loop interleaves all of them before any finishes.

The fix keys the work itself.
The first caller wraps `load(key)` in a Task and stores it in `pending`; later callers find the Task and await it too.
A Task can be awaited any number of times: every awaiter is resumed with the same result, or the same exception raised.

The check and the insert have no `await` between them, so no other caller can slip in and start a second load.

Removing the entry when the task finishes (here with `add_done_callback`) is what makes this request coalescing rather than caching, and it means a failure is not remembered: the next `get` starts fresh.

One sharp edge: if one awaiter is cancelled, `await task` cancels the shared task for everyone.
Production versions await `asyncio.shield(task)` so a single impatient caller cannot cancel the shared load.

Rule of thumb: dedupe in-flight work by storing the future, not the result.
Go's `singleflight` and DataLoader in GraphQL are the same idea.
