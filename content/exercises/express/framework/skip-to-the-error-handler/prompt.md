`runStack` already runs layers in order and answers 404 off the end.
Add error routing, the way Express does it:

- `next(err)` skips every ordinary layer and goes to the next layer declared with four parameters, `(err, req, res, next)`.
- Four-parameter layers are skipped when there is no error.
- An error that runs off the end gets `500` with `{ error: "Internal Server Error" }`.
