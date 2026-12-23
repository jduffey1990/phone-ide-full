`idempotency(store)` returns a middleware for POST requests that carry an `Idempotency-Key` header.

- The first request with a key runs normally, and the response it gets (`status` and JSON `body`) is saved in `store`, a Map, under that key.
- A later request with the same key gets the saved response replayed, and the route handler does not run again.
- A 5xx response is not saved, so a retry after a server error gets a real second try.
- Requests that are not POST, or have no key, pass straight through.
