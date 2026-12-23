`tail` always points at the promise for "everything queued so far has settled".
`tail.then(task)` registers `task` to be called only when that promise fulfills, so each new task starts after the previous one finishes, no matter when `run` was called.
Moving `tail` to the new promise extends the chain by one link.

The subtle part is what goes into `tail`.
If it were `result` itself, one rejected task would make `tail` rejected, and `.then(task)` on a rejected promise skips `task` and passes the rejection along: every later task would fail without running.
`result.catch(() => {})` is a promise that always fulfills once the task settles, which is exactly the "previous one is done" signal you need.

The caller still gets `result`, the unswallowed promise, so their own failure reaches them.
And because `tail` has a handler attached, the swallowed copy never counts as unhandled.

Rule of thumb: in a promise chain used for ordering, separate the ordering promise from the result promise.
This is the core of a mutex, a write queue for a file, or a rate-limited client.
