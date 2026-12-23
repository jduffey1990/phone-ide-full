`save(store, key, value)` does not run `save`.
It allocates a coroutine object: a paused frame holding the arguments, parked before the first line of the body.
The body runs only when something drives that object, either `await` in another coroutine or the event loop through a Task.

In the stub each coroutine is created and immediately dropped.
When the garbage collector frees a coroutine that never started, Python prints `RuntimeWarning: coroutine 'save' was never awaited`, which is the only trace the bug leaves.

`await save(...)` runs the body inside the current task, suspending `save_all` at the `sleep(0)` and resuming it when `save` returns.

Rule of thumb: an `async def` call with nothing in front of it (no `await`, no `create_task`, no `gather`) is almost always a bug.
Linters flag it as "coroutine not awaited" for that reason.
