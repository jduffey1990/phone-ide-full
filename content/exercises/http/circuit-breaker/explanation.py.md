`except Exception: ...; raise` records the failure and re-raises the same exception object, which is what keeps errors unchanged for the caller.
`CancelledError` is a `BaseException`, so a cancelled call is not counted as a service failure.
Pass `time.monotonic` as the clock in production.
