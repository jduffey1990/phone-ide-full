Express 4 calls a handler as `fn(req, res, next)` inside a `try`/`catch`.
That catches a synchronous throw, but an `async` function never throws synchronously: it returns a promise, and its errors become that promise's rejection.
Express ignores the return value, so the rejection is unhandled, `next(err)` is never called, and the request hangs until the client times out.

The wrapper is itself an `async` function: `await fn(...)` turns a rejection into a throw inside the `try`, and a plain function that throws synchronously throws inside the same `try`.
Both land in `catch`, which calls `next(err)`.
Writing `fn(...).catch(next)` instead breaks on plain functions, which either throw before `.catch` is reached or return something with no `.catch`.

Rule of thumb: in Express 4, wrap every async handler (or use `express-async-errors`).
Express 5 forwards rejected promises itself, and Hapi has always awaited handlers: a thrown Boom error becomes its response.
