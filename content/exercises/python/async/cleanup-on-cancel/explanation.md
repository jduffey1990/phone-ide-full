`task.cancel()` makes the event loop resume the task by throwing `CancelledError` into the coroutine at the `await` where it is paused.
From the coroutine's point of view, `await work(conn)` raised an exception, exactly like the `ValueError` case.
The lines after it never run, so `pool.release(conn)` is skipped.

`try`/`finally` runs the release on every way out: return, exception, or cancellation.
It does not catch anything, so the error or the `CancelledError` keeps travelling up and the task is still marked cancelled.

`CancelledError` is a `BaseException` since Python 3.8, so `except Exception` would not see it at all.
That is deliberate: it keeps generic error handlers from swallowing cancellation.

Rule of thumb: anything you acquire before an `await` is released in a `finally` or by an `async with`.
