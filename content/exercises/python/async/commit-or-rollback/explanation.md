`@asynccontextmanager` turns the generator into an object with `__aenter__` and `__aexit__`.
`__aenter__` runs the body up to `yield`.
`__aexit__` resumes it: by plain resumption if the block finished, or by throwing the block's exception into the generator at the `yield` line if it failed.

In the stub there is no `try` around the `yield`, so the thrown exception just propagates out of the generator and `commit` is skipped, but nothing rolls back either.
The transaction stays open on the connection.

Catching it at the `yield` is the fix, and the catch has to be `BaseException`.
A cancelled task delivers `CancelledError`, which is a `BaseException` since Python 3.8; `except Exception` lets it through untouched and leaves the transaction open exactly when a timeout fires.
The bare `raise` keeps the cancellation going, so the task still ends up cancelled.

Rule of thumb: cleanup that must happen on every failure catches `BaseException` and re-raises, or lives in `finally`.
