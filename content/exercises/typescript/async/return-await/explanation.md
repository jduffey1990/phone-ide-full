`load()` returns a promise immediately; it has not failed yet, it just has not finished.
`return load()` hands that pending promise out of the `try` block, the block exits normally, and the `catch` is gone before anything goes wrong.
The async function's own promise then adopts it, so when it rejects, the rejection goes straight to the caller.

`return await load()` suspends inside the `try`.
When the promise rejects, the engine resumes the function by throwing at that `await`, which is still lexically inside the `try`, so the `catch` runs.

Outside of a `try` (or `finally`), `return await` and `return` behave the same, and the extra await is harmless.
It also keeps this function's frame in async stack traces.

Rule of thumb: inside `try`, always `return await`.
Some lint configs (`@typescript-eslint/return-await` set to `in-try-catch`) enforce exactly this.
