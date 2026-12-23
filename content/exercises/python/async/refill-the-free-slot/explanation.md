With chunks, `gather` waits for every fetch in the chunk, so each chunk takes as long as its slowest member.
While fetch 1 grinds on, the slot fetch 2 used sits empty: total time is the sum of the chunk maximums.

A semaphore makes the limit a running count instead of a batch boundary.
Every fetch is a task waiting at the semaphore; when any one finishes, its `async with` releases a permit and the next waiting task starts immediately.
Total time approaches the sum of all fetch times divided by `limit`, and one straggler only costs its own slot.

The same reasoning applies to `Promise.all` over chunks in JavaScript, and to SQL batch jobs that commit per chunk.

Rule of thumb: limit concurrency with a shared counter (semaphore or worker pool), not with chunk boundaries.
