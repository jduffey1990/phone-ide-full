`poll` calls `check()` over and over, logging failures, until it is cancelled.
On the way out it logs `"stopped"`.

It logs correctly, but code that cancels it cannot tell it was cancelled: wrapped in `asyncio.timeout`, the timeout never fires.
Fix it so cancellation still reaches whoever asked for it, and `"stopped"` is still logged.
