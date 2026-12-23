Express's router keeps an array of layers and, per request, an index into it.
`next` is a closure over that index: each call takes the layer at the index, advances it, and calls the layer with the same `next`.
That makes dispatch a chain of callbacks rather than a loop, which is exactly why a layer can stop it (by not calling `next`) or resume it later (by calling `next` after an `await`).

When `next` runs out of layers, Express hands the request to its final handler, the `finalhandler` package, which answers 404.
That is why an unmatched route in Express is a 404 with no route code involved: the request fell off the end of the stack.

Rule of thumb: order is behavior.
Body parsing before validation, auth before routes, the 404 and error handlers last.
Hapi has no ordered stack: routes are matched by path and method from a table, and cross-cutting code hooks into named lifecycle points (`onRequest`, `onPreAuth`, `onPreHandler`) instead.
