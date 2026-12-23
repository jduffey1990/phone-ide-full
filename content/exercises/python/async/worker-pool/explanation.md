A worker pool turns concurrency into a resource you count: `workers` tasks exist, and each one loops, taking the next job off the queue.
A job waits in the queue as plain data, not as a paused task, so a million jobs cost a million small tuples rather than a million coroutine frames.

The queue is safe to share without a lock because asyncio switches tasks only at `await`.
`queue.empty()` followed by `get_nowait()` has no `await` between them, so no other worker can take the job in between.

Here every job is queued before the workers start, so a worker can stop when the queue is empty and `gather` on the workers is the whole shutdown.
When jobs keep arriving while workers run, empty no longer means done: workers block on `await queue.get()` and need an explicit signal to stop, which is the next exercise.

Each job carries its index so results land in input order even though workers finish out of order.

Rule of thumb: use a semaphore when you already have the list of coroutines, a worker pool when the work is a stream or very large.
