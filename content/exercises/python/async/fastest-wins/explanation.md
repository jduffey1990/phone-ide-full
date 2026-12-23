`asyncio.wait(tasks, return_when=FIRST_COMPLETED)` suspends until at least one task is done and returns two sets, `done` and `pending`.
It does not touch the pending ones: they keep running and keep holding sockets, memory, and server time.

`task.cancel()` does not stop a task on the spot either.
It sets a flag and schedules the task to wake up with `CancelledError` raised at the `await` where it is paused.
Its `except` and `finally` blocks run on that next step, which happens after your function has already moved on.

`await asyncio.gather(*tasks, return_exceptions=True)` after cancelling waits for every task to actually finish unwinding, and turns their `CancelledError`s into values instead of raising them.
Putting the cleanup in `finally` means it also runs if `fastest` is itself cancelled.

Rule of thumb: cancel, then await what you cancelled.
Python 3.11's `TaskGroup` and `asyncio.timeout` do this for you, which is why they are preferred over hand-rolled cancellation.
