`asyncio.timeout` and `TaskGroup` both work by cancelling a task and then looking at how it ended.
`asyncio.timeout` converts the `CancelledError` coming out of its block into `TimeoutError`.
If the block returns normally instead, the context manager sees a clean exit and raises nothing, so the caller never learns the deadline passed.
`task.cancelled()` is likewise true only if `CancelledError` escaped the coroutine.

The stub catches the exception and returns.
From the outside that is indistinguishable from `poll` deciding to stop on its own.

A bare `raise` after the logging line re-raises the same `CancelledError`, so the cleanup runs and the signal keeps travelling.
`try`/`finally` around the loop is an equivalent shape.

Rule of thumb: you may catch `CancelledError` to clean up, but finish with `raise`.
Swallowing it is only right in the rare code that owns the cancel, and then it should call `task.uncancel()`.
