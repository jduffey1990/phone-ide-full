`loadParam(find)` returns a param callback in the shape `app.param("id", ...)` uses: `(req, res, next, id)`.

- When `await find(id)` gives an item, store it as `req.item` and call `next()`.
- When it gives `null` or `undefined`, answer `404` with `{ error: "Not Found" }`.
- When `find` fails, pass the error to `next(err)`: a broken database is not a missing record.
