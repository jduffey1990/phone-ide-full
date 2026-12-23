Calling `fetch_json(url)` only builds a coroutine: nothing is sent until it is awaited or handed to the event loop.
`asyncio.gather(a, b)` schedules both and returns their results in argument order.
Two `await` lines in a row can never overlap, however the calls are arranged.
