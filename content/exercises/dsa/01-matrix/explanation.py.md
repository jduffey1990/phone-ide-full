Build the result with `[[-1] * cols for _ in range(rows)]`.
`[[-1] * cols] * rows` repeats one row object, so writing a distance into one row writes it into all of them.
Use `collections.deque` with `popleft()` for the queue: `list.pop(0)` shifts every remaining item.
