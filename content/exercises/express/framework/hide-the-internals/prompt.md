`errorResponse(err, requestId)` decides what the client sees for an error, as `{ status, body }`.

- The status is `err.status` or `err.statusCode` when it is an error status (400 to 599), otherwise `500`.
- A 4xx body is `{ error: { status, message } }` with the error's message: it describes the client's mistake.
- A 5xx body is `{ error: { status, message: "Internal Server Error", requestId } }`: never the error's message, never its stack.
- Anything can be thrown, including a string or `null`.
