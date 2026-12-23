`requireJson` lets a request through only when its `Content-Type` is JSON (a `; charset=...` suffix is fine).
Anything else gets a `415` with `{ error: "Content-Type must be application/json" }`.

Right now a rejected request is answered and then handed on anyway, so the route handler runs and tries to answer a second time.
