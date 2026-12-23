`asyncio.gather` returns results in argument order.
Without the inner `try`, the first exception propagates out of `gather` and the other results are lost to the caller.
`gather(..., return_exceptions=True)` is the built-in alternative: it hands back the exception objects in place, and you map them to `None` afterwards.
