`fetch_json` raises `FetchError` with a `.status` for a non-2xx answer, so the `except` names exactly `FetchError`.
`except Exception` or `gather(..., return_exceptions=True)` would catch a `TypeError` too.

`asyncio.Semaphore(limit)` is the cap: each task holds a permit for the length of its request.
Writing into the two dicts from several tasks needs no lock, because each write is a single step with no `await` inside it.
