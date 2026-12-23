asyncio runs one task at a time, so it is tempting to think shared state is safe.
It is safe between awaits, not across them.

Trace two spends: task A checks `100 < 80` (false), then hits `await self.approve(...)` and suspends.
The loop runs task B, which checks the balance, still 100, and also suspends at approval.
Both resume, both subtract, and the balance ends at -60.
The check was true when it ran and stale by the time it was acted on.

`asyncio.Lock` makes the whole check-approve-subtract sequence one critical section.
B parks at `async with self.lock` until A releases it, and then sees A's write.

The lock is created in `__init__`, once per wallet.
A lock created inside `spend` would be a new lock per call and protect nothing.

Rule of thumb: if you read shared state, await, then write based on what you read, hold a lock across all three, or re-check after the await.
The same race exists in SQL as read-then-update, where the fix is `SELECT ... FOR UPDATE` or a conditional `UPDATE ... WHERE balance >= :amount`.
