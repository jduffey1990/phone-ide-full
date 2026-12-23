`asyncio.Queue()` with no `maxsize` is unbounded, so `await queue.put(item)` never actually waits: it appends and returns without yielding to the loop.
The producer's `for` loop therefore reads the whole source before the consumer task gets its first turn, and every item sits in memory at once.

`asyncio.Queue(maxsize=size)` changes `put`.
When the queue already holds `size` items, `put` parks the producer until a `get` frees a slot.
Now the slow consumer sets the pace, and the producer is at most `size` queued items plus the one it is holding plus the one being handled ahead.

That is backpressure: the slowest stage pushes back on the stages before it instead of letting work pile up between them.
Node streams do the same thing with `highWaterMark` and the return value of `write()`.

Rule of thumb: a queue between a fast producer and a slow consumer always gets a `maxsize`.
