Write the core of Express: `runStack(stack, req, res)` runs the middleware in `stack` in order, each as `layer(req, res, next)`.

- A layer moves on to the next one only by calling `next()`.
- A layer that does not call `next()` ends the chain, even if it calls it later, after an `await`.
- When `next()` is called after the last layer, answer `404` with `{ error: "Not Found" }`.
