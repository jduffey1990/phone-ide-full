`Promise.race` subscribes to every promise you give it and settles with whichever settles first.
It cannot stop the others, because a promise is only a placeholder for a result: it has no handle on the work that will produce it.
When the timeout wins, the task's request is still open, its callbacks still run, and whatever it writes still gets written.

`AbortController` is the cancel handle.
The task receives `controller.signal` and passes it on (`fetch(url, { signal })` aborts the request and rejects with an `AbortError`); calling `controller.abort()` flips `signal.aborted` and fires its `abort` event.

The other leak runs the opposite way.
When the task wins, the timer is still scheduled, so a pending callback keeps the closure (and in Node, the process) alive for the full `ms`.
`finally` covers success, task failure, and timeout in one place.

Rule of thumb: every timeout needs two cleanups: abort the work on timeout, clear the timer on completion.
`AbortSignal.timeout(ms)` and `AbortSignal.any` package the first half when you do not need a fake clock.
