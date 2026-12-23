A client that sends a POST and then loses the connection cannot know whether the order was created.
Retrying might create it twice; not retrying might create it zero times.
The `Idempotency-Key` header lets the client say "this is the same attempt as before", and the server promises to do the work at most once per key.

The middleware sees the request before the handler and the response after it.
To see the response, it wraps `res.json`: Express middleware cannot observe a response any other way, so it replaces the method on this one `res` object with a version that records `statusCode` and the body, then calls the original (bound, so `this` is still `res`).
A repeat with the same key never reaches `next`, so the handler, and its side effects, do not run.

5xx responses are left unsaved: the work may not have happened, and the point of retrying a server error is to try again.

Rule of thumb: every POST that creates or charges something should accept an idempotency key (Stripe's API is the reference design).
In production the store is shared (Redis or a database row with a unique key), entries expire, and a second request arriving while the first is still running gets a 409.
In Hapi the same shape is an `onPreHandler` extension that returns `h.response(saved).code(status).takeover()`.
