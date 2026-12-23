Node lowercases incoming header names, so the header is `req.headers.authorization`, and it is `undefined` when the client sent none.
Everything after that is attacker-controlled text: any scheme, any number of spaces, any token.

An auth middleware is the one place that turns that text into a trusted `req.user`.
Handlers after it read `req.user.id` without checking, so the middleware must never call `next()` with `req.user` missing.
The stub does exactly that for an unknown token (`req.user` is `undefined` and the request goes on) and crashes with a 500 for a missing header.

Defaulting the header to `""` makes "missing" just another malformed value, and requiring a found user covers every bad case with one `if`.
The `WWW-Authenticate` header is what HTTP requires on a 401: it names the scheme the client should use.

Rule of thumb: authenticate once, at the edge, and fail closed.
In Hapi this is an auth scheme plus strategy: the scheme's `authenticate` returns `h.authenticated({ credentials })` or throws `Boom.unauthorized(null, "Bearer")`, and handlers read `request.auth.credentials`.
