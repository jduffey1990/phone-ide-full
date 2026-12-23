`for _ in range(len(q))` reads `len(q)` once, before the loop body queues the next round, so it drains exactly one minute's worth.
Use `collections.deque` and `popleft()`: `list.pop(0)` shifts every remaining item.
