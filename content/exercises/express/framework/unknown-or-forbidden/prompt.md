`requireRole(role)` returns a middleware that runs after authentication, which sets `req.user` (with a `roles` array) when it knows the caller.

- No `req.user`: `401` with `{ error: "unauthorized" }`.
- A user without `role`: `403` with `{ error: "forbidden" }`.
- A user with `role`: `next()`.
