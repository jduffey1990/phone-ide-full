`retry(fn, { attempts, baseMs, sleep })` calls the async `fn` until it succeeds, up to `attempts` times in total, and resolves to its result.

Between attempts it waits, doubling each time: `baseMs`, then `2 * baseMs`, then `4 * baseMs`.
After the last failed attempt it does not wait; it rejects with that last error.

`sleep(ms)` returns a promise.
Tests pass a fake that records the waits.
