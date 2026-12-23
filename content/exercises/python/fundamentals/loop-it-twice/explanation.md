A `for` loop calls `iter(obj)`, which calls `obj.__iter__()`, then calls `next()` on whatever came back until `StopIteration`.
When `__iter__` returns `self`, every loop shares one position, so the first loop leaves it at the end.

Making `__iter__` a generator function means each call builds a new generator object with its own position.
Nested loops get independent iterators, and the playlist itself holds no loop state.
`return iter(self.songs)` works just as well.

Rule of thumb: containers implement `__iter__` only, returning something new each time.
Implement `__next__` only on objects that really are one-shot streams.
