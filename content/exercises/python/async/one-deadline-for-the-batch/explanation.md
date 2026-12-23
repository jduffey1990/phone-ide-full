`asyncio.wait(tasks, timeout=seconds)` suspends until every task is done or the timer fires, whichever comes first.
Then it returns two sets: `done` and `pending`.
Unlike `wait_for`, it never cancels anything; it only stops waiting.
The pending tasks are still scheduled on the loop and will run to completion unless you cancel them.

So the batch version is: create the tasks, `wait` once with the deadline, cancel `pending`, and `gather` the cancelled ones with `return_exceptions=True` so their unwinding finishes before you return.

Two details trip people up.
`asyncio.wait` raises `ValueError` on an empty collection, hence the guard.
And since Python 3.11 it refuses bare coroutines: wrap them in tasks first, which you need anyway to map each task back to its id.

Rule of thumb: `wait_for` and `asyncio.timeout` are a deadline for one thing and cancel it; `wait` with a timeout is a deadline for a group and leaves cleanup to you.
