`withLock(lock, work)` acquires the lock, runs `work()`, releases the lock, and returns what `work` returned.

If `work` throws, the lock is still released and the same error still reaches the caller.
