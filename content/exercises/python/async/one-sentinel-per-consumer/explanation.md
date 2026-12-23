`await queue.get()` on an empty queue parks the consumer on an internal future that only a `put` will resolve.
It has no way to see that the producer's loop has ended.
The only signal it can receive is an item.

`DONE` is a sentinel: a unique object that cannot be confused with real data (`is` compares identity, so even `None` items are safe).
Each consumer takes exactly one item per `get`, so one sentinel stops exactly one consumer.
With three consumers and one sentinel, the first to see it exits and the other two wait forever, and `gather` with them.

The fix is one sentinel per consumer, put after the last real item so every real item is handled first.

Alternatives: cancel the consumers after `await queue.join()` (needs `task_done`), or `queue.shutdown()` in Python 3.13, which Pyodide's 3.12 does not have.

Rule of thumb: a stream needs an explicit end-of-stream message, and every reader needs its own copy.
