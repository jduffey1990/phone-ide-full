`pipeline` streams items from the async iterable `source` through a queue to `consumers` workers, which each `await handle(item)`.
With one consumer it works.
With more than one it never returns.

Fix the shutdown so `pipeline` returns once every item is handled, for any number of consumers.
