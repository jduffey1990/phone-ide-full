An `asyncio.Semaphore(n)` is a counter plus a queue of waiting tasks.
`async with permits:` decrements the counter on the way in; when it is already zero, the task parks in the queue instead of running.
On the way out the counter goes back up and the first parked task wakes.

`gather` still creates a task for every id up front, but each one stops at the semaphore before touching the network.
So there are 10,000 cheap paused coroutines, and only `limit` real requests.

The `async with` also matters: it releases the permit on every exit path, including an exception or a cancel, so a failing fetch cannot leak a slot and slowly shrink the pool to zero.

Rule of thumb: bound fan-out at the call site with a semaphore.
For very large batches, a fixed pool of workers reading a queue avoids creating all the paused tasks at once.
