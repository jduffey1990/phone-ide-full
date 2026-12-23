Express does not watch `res`.
Answering with `res.json` writes the response, but the only thing that moves the request along the stack is a call to `next`, and the only thing that stops it is not calling `next`.
So after a 415 the route handler still runs, calls `res.json` again, and Node throws `ERR_HTTP_HEADERS_SENT`: "Cannot set headers after they are sent to the client".

The fix is one `return`.
Many codebases write `return res.status(415).json(...)` to make "this path ends here" impossible to miss.

Rule of thumb: every branch of a middleware ends in exactly one of: a response, `next()`, or `next(err)`.
In Hapi the same split is explicit: a lifecycle method returns `h.continue` to pass on, or a response (with `.takeover()` in an extension) to stop.
