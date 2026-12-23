`app.param("id", fn)` runs `fn` once per request, before any route with `:id` in its path, with the parameter's value as the fourth argument.
It is the natural place to load the resource, so every route under `/users/:id` starts with `req.item` already there or the request already answered.

The stub folds two outcomes into one.
A lookup that finds nothing resolves to `null`, which is not an error, so it lands in `next()` with `req.item` set to `null`, and the handler crashes on `req.item.name`.
A lookup that fails (timeout, refused connection, bad SQL) is turned into a 404, which tells the client the record does not exist when the truth is that you could not check: clients may delete their local copy, caches may store the 404, and your error monitoring never hears about the outage.

Keeping `next()` outside the `try` matters for the same reason: an error thrown further down the chain should not be caught here and misreported as a 404.

Rule of thumb: not found is a 404, failure is a 5xx through the error handler, and the two never share a `catch`.
In Hapi this is a route `pre` method that returns the item or throws `Boom.notFound()`, with real failures left to propagate as 500s.
