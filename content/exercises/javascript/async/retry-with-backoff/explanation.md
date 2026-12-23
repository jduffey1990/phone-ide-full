`return fn()` inside a `try` returns the promise itself.
The `try` block is finished the moment the promise is handed back, long before it rejects, so the `catch` never sees the rejection.
`return await fn()` suspends inside the `try`; when the promise rejects, the `await` throws right there, inside the block, and the `catch` runs.

That is the one place `return await` is not redundant: inside `try`, `catch`, or `finally`.
(`@typescript-eslint/return-await` with `in-try-catch` enforces it.)

The rest is bookkeeping: count attempts, rethrow on the last, and wait `baseMs * 2 ** (attempt - 1)` before each new try.
Injecting `sleep` keeps the test instant and lets it check the waits exactly.

Rule of thumb: retry only what can succeed on a second try (timeouts, 429, 503), not a 400.
In production add jitter, a random fraction of each wait, so many clients do not retry in lockstep.
