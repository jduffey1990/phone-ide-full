`async with asyncio.timeout(seconds) as deadline:` cancels the task inside the block when the time is up, and turns that cancellation into `TimeoutError` on the way out.
Cancelling is what stops the request: the pending `await` raises `CancelledError` inside the HTTP call, which closes the connection.

`deadline.expired()` is the "was it mine" check.
A `TimeoutError` raised by the request itself passes through the same `except`, and `expired()` is false for it.

The context manager removes its own timer when the block exits, so there is nothing to clear by hand.
`asyncio.wait_for(coro, seconds)` cancels too, but cannot tell you whose timeout fired.
