Each worker is an async loop: take the next index, await that item, repeat until the index runs off the end.
`Promise.all` starts `limit` workers and waits until all of them run dry.

The shared `next` counter is safe without a lock because JavaScript runs one piece of code at a time: `const i = next++` completes before any other worker can resume.
Every worker blocks only on its own `await`, so when one finishes it immediately claims the next index, while the others keep going.

Writing results by index keeps item order regardless of finish order.

The tempting alternative, batching (`Promise.all` on chunks of `limit`), waits for the slowest item in every chunk before starting the next chunk, so one slow call idles the other slots.

Rule of thumb: worker pool, not batches.
Libraries like `p-limit` do the same with a queue.
