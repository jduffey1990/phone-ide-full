In the stub, two callers that arrive together both find `value` still `undefined`, because neither has finished its `await` yet.
Both call `init`: two database pools, two token refreshes.

Store the promise instead, synchronously, on the first call.
`??=` assigns only when `pending` is `null`, and it happens before anything awaits, so every later caller, including ones that arrive mid-flight, gets the very same promise object and waits on the same work.

The `.catch` resets `pending` so the next call retries, then rethrows so the callers who were waiting still see the error.
Without the reset, a single failure would be cached forever.

Rule of thumb: memoize the promise, not the value.
The same move fixes "refresh the auth token once even when ten requests notice it expired at once".
