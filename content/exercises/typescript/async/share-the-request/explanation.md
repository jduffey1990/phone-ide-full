A cache of values cannot help concurrent callers: the second call arrives while the first is still waiting, finds nothing cached, and starts its own request.

A promise can be handed out before it settles, and any number of callers can `await` the same one; each gets the same value or the same rejection.
So the map stores the promise as soon as the load starts, and the second caller gets that promise instead of a new request.

`.finally(() => inFlight.delete(key))` runs on success and on failure.
Without it a rejected promise would sit in the map and every future call would get the same old error.
Note that `finally` returns a new promise that settles the same way as the original, so callers still see the result or the error.

This is in-flight deduplication only; nothing is cached after settling.
Adding a time-to-live cache on top is a separate decision about staleness.

Rule of thumb: when deduplicating async work, key the map by request and store promises, and always clear the entry on settle.
DataLoader, SWR, and React Query all do this underneath.
