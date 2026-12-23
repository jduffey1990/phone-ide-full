A `try` block finishes with a completion record: normal, return-with-a-value, or throw-with-an-error.
Before that record is acted on, the `finally` block runs.

If `finally` completes normally, the original record carries on: the value is returned, or the error keeps propagating.
If `finally` has its own `return` (or throws), that replaces the original record, and a pending error is silently thrown away.
That is why `return` inside `finally` is a bug magnet, and why ESLint has `no-unsafe-finally`.

Acquire before the `try`: if acquiring throws, there is nothing to release.

Rule of thumb: `try`/`finally` for cleanup, `try`/`catch` only where you can actually handle the error.
Async code is the same, with `await` inside the `try`.
