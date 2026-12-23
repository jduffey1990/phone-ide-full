`requestId(makeId)` returns a middleware that gives every request an id.

- Reuse the incoming `X-Request-Id` when it is 1 to 64 characters of letters, digits, and dashes; otherwise use `makeId()`.
- Store it as `req.id`, send it back in the `X-Request-Id` response header, then call `next()`.
