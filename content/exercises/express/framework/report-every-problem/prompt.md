`validateBody(schema)` returns a middleware checking `req.body` against `schema`, which maps each required field to `"string"`, `"number"`, or `"boolean"`.

On any problem it answers `400` with `{ error: "invalid body", details }`, where `details` lists every problem in schema order as `{ field, problem }`, and `problem` is `"missing"` (absent or `null`) or `"expected <type>"`.

Right now it reports only the first problem.
