`Promise.all(items.map(fn))` calls `fn` for every item in the same tick, so every request is in flight at once: fine for 4, a self-inflicted outage for 4,000.

The pool starts `limit` worker loops.
Each worker claims the next index with `next++`, awaits that one call, and loops.
JavaScript runs one piece of code at a time on the event loop, so `const i = next++` can never be interleaved: two workers never claim the same index.
Whenever any call finishes, the worker that was waiting on it immediately claims the next item, so the pool stays full until the list runs out.

Writing into `results[i]` instead of pushing keeps input order no matter which call finishes first.

Splitting into chunks of `limit` and awaiting each chunk with `Promise.all` also caps concurrency, but each chunk waits for its slowest member, leaving slots idle.

Rule of thumb: bound concurrency on anything that talks to a shared resource, and use workers over a shared cursor rather than batches.
If one call rejects here, `mapLimit` rejects, while the other workers finish their current call and stop.
