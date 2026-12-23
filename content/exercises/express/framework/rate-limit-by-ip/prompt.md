`rateLimit({ limit, windowMs, now })` returns a middleware that allows each `req.ip` at most `limit` requests per window.

- A client's window starts with its first request and lasts `windowMs`; the next request after it ends starts a new window.
- Over the limit: `429` with `{ error: "too many requests" }` and a `Retry-After` header holding the seconds until the window ends, rounded up.
- Each IP is counted separately.

`now()` returns the time in milliseconds.
Tests pass a fake clock.
