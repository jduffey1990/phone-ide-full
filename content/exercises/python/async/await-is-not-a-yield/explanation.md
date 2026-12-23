The event loop can only switch tasks when the running task hands control back to it.
That happens when a coroutine reaches a real suspension point: some awaitable at the bottom of the chain yields to the loop, like a Future that is not done yet, or `asyncio.sleep`.

`await tick(...)` does not get that far.
`tick` has no awaits inside, so awaiting it is just a function call through the coroutine protocol: it runs to its end and returns without the loop ever seeing it.
The first ticker therefore appends three times in one go.

`await asyncio.sleep(0)` is the explicit "let others run" point: it yields once to the loop, which runs every other ready task for one step before coming back.

Rule of thumb: `await` marks where a switch may happen, not where it does.
A long CPU loop with awaits on helpers that never suspend still starves the loop.
