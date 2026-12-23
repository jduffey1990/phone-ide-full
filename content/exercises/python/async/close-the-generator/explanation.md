After `break`, the async generator is frozen at its `yield`, inside the `try`.
Its `finally` only runs when someone resumes it with an exception, which is what `aclose()` does: it throws `GeneratorExit` in at the `yield`, lets the `finally` run, and awaits it to the end.

For a plain generator, CPython calls `close()` as soon as the last reference disappears.
An async generator cannot be closed that way, because its cleanup may need to `await`.
Instead the event loop's finalizer hook schedules `aclose()` as a separate task some time later, and only once the object is garbage collected.
Here the caller still holds `source`, so that never happens before `first_n` returns: the cursor stays open.

`contextlib.aclosing(source)` calls `await source.aclose()` on the way out of the `async with`, so the cleanup runs at a known point, on every path, including an exception in the loop body.

Rule of thumb: when you may stop iterating an async generator early, wrap it in `aclosing`.
