`asyncio.as_completed(aws)` wraps each awaitable in a Task, then hands you an iterator of placeholder awaitables.
The first placeholder resolves with whichever task finishes first, the second with the next to finish, and so on.
What you get back is a result, not the task or the argument that produced it.

So `zip(ids, as_completed(...))` pairs the first id with the fastest result, which is only right by luck.

The fix is to make the key part of the result: a small wrapper coroutine returns `(item_id, await fetch(item_id))`, and each pair carries its own identity through the reordering.

Rule of thumb: when the order of results is not the order of inputs, results must carry their keys.
`gather` keeps input order and needs no keys; `as_completed` trades that away for the chance to act on the fastest result first.
