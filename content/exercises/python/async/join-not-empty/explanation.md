`queue.empty()` is about the queue's storage: it turns true the instant the last item is taken by `get()`.
At that moment the worker holding that item has only just started handling it.
Cancelling the workers then throws `CancelledError` into `handle`, and that item is lost.

`asyncio.Queue` also keeps a second counter of unfinished tasks.
Every `put` increments it; only `queue.task_done()` decrements it.
`await queue.join()` sleeps until that counter reaches zero, which means every item was not just taken but reported finished.

Calling `task_done()` in a `finally` keeps the count right even when `handle` raises; otherwise one failed item makes `join()` wait forever.

Rule of thumb: "nothing left to take" is `empty()`, "nothing left to do" is `join()`.
The busy-wait loop is a smell on its own: polling with `sleep(0)` burns the loop instead of sleeping on an event.
