Use `collections.deque` for the queue: `popleft()` is O(1), while `list.pop(0)` shifts every remaining item.
`for _ in range(len(q))` evaluates `len(q)` once, before the loop body adds children, which is exactly the snapshot the idea needs.
