`bearerAuth(tokens)` returns a middleware for `Authorization: Bearer <token>`, where `tokens` is a Map from token to user.

- A known token sets `req.user` and calls `next()`.
- Anything else answers `401` with `{ error: "unauthorized" }` and the header `WWW-Authenticate: Bearer`, and does not call `next`: no header, another scheme, no token, an unknown token.
- The word `Bearer` is case-insensitive.
