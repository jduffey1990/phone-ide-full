When one child of a plain `gather` raises, `gather` marks its own future as failed with that exception and your `await` raises.
Nothing is done to the other children: they stay scheduled and run to completion with nobody listening, holding their connections and possibly logging "Task exception was never retrieved" later.

`asyncio.TaskGroup` (Python 3.11) makes the tasks children of a block.
When one fails, the group cancels every other task in it, waits for all of them to finish unwinding, and only then raises, as an `ExceptionGroup` holding every failure that happened (more than one can fail before the cancels land).
When the block exits normally, every task is done, so `task.result()` is safe.

Rule of thumb: a `TaskGroup` is structured concurrency, no task outlives the block that started it.
Prefer it to bare `gather` for any batch where one failure makes the rest pointless.
