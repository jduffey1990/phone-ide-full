Apply `fn` to every item with at most `limit` calls running at once, and return the results in input order.

When one call finishes, the next item should start right away, without waiting for the rest of its batch.

`mapLimit([1, 2, 3, 4], 2, fn)` runs two at a time and resolves to `[fn(1)'s result, ..., fn(4)'s result]`.
