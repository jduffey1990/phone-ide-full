`mapLimit(items, limit, fn)` calls the async `fn` on every item, with at most `limit` calls running at the same time, and resolves to the results in item order.

As soon as one call finishes, the next item starts: never fewer than `limit` running while items are waiting.

`await mapLimit([1, 2, 3, 4, 5], 2, fetchUser)` resolves to the five users, in that order, with two requests in flight at a time.
