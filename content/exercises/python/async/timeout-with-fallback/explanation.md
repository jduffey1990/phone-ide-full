`asyncio.wait_for(coro, seconds)` runs the coroutine as a task and arms a timer on the event loop.
If the timer fires first, it cancels the task, waits for it to finish unwinding, then raises `TimeoutError` in your code.
The fetch sees `CancelledError` at whatever it was awaiting, so its cleanup runs.

Since Python 3.11, `asyncio.TimeoutError` is the builtin `TimeoutError`, so `except TimeoutError` is the right catch.
`except Exception` would also turn a `KeyError`, a bad response, or a bug into a quiet default price, which is the kind of failure nobody finds until the numbers are wrong.

`async with asyncio.timeout(seconds):` around the await does the same thing and reads better when several awaits share one deadline.

Rule of thumb: every network call gets a timeout, and the fallback catches only the timeout.
