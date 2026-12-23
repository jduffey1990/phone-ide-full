`asyncHandler(fn)` wraps a route handler so that any error it produces, thrown or rejected, is passed to `next(err)`.

- `fn` may be an `async` function, or a plain function that throws.
- A handler that succeeds does not call `next`.
- The wrapper itself must never throw.
