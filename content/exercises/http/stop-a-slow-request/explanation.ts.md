`fetch(url, { signal })` subscribes to the signal.
When the signal aborts, the browser closes the connection and the fetch promise rejects with a `DOMException` named `AbortError`, also while the body is still being read.
`Promise.race` against a timer does none of that.

In the `catch`, `controller.signal.aborted` says it was your timer; `err.name === "AbortError"` only says somebody aborted.

`return await res.json()` keeps the body read inside the `try`, so a slow body is covered by the same timeout.
`finally` with `clearTimeout` runs on every path.

`AbortSignal.timeout(ms)` does this in one call when you do not need to tell timeouts apart, and `AbortSignal.any([userSignal, timeoutSignal])` combines a user's cancel with a timeout.
