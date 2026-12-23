Express decides whether a layer is an error handler by reading `fn.length`, the count of declared parameters.
Four means error handler; anything else means ordinary middleware.
Deleting `next` because it looks unused turns the error handler into a three-parameter middleware, which Express skips during error flow (and calls with the wrong arguments during normal flow).
Errors then fall through to the default handler.

`next` is also not really unused.
If the response has already started streaming when an error happens, a new status and body cannot be sent; Express's docs say to call `next(err)` so the default handler can close the connection.

Rule of thumb: configure `no-unused-vars` with `args: "after-used"` or `argsIgnorePattern: "^_"` and name it `_next` if you must, but never remove it.
In Hapi there is no signature trick: errors are thrown (Boom) and reshaped in one `onPreResponse` extension.
