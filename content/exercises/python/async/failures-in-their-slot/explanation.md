Plain `gather` raises the first exception any of its tasks raises, right away.
The other tasks are not cancelled, they keep running, but their results are gone: the list is never built.

With `return_exceptions=True`, `gather` treats an exception as just another outcome.
It waits for every task, then builds the list with each result or exception in the slot matching its argument, so `zip(ids, results)` lines up.

The split checks `isinstance(result, Exception)`.
A `CancelledError` from a cancelled child is a `BaseException`, not an `Exception`, so it would land in `ok`; if children can be cancelled from elsewhere, check `BaseException` instead.

Rule of thumb: `return_exceptions=True` when you want a report on every item; plain `gather` or a `TaskGroup` when any failure should stop the batch.
