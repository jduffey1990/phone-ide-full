`fetch` rejects only when no response arrived at all.
An error status is an ordinary resolved `Response` with `ok` set to `false`, so the split is already made for you: read `res.status` for the per-item failure, and do not add a `catch`.
A `try`/`catch` around the request, or `Promise.allSettled`, would swallow a `TypeError` along with it.

There is no built-in semaphore.
The usual cap is `limit` workers that each take the next id from a shared index until none are left; the index needs no lock because nothing awaits between reading and incrementing it.
