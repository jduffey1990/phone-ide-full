Every function has a `length`: the number of parameters it declares before any default or rest parameter.
Express's `Layer` checks it.
In normal flow it calls only layers with fewer than four parameters; once `next` has been called with an argument, it calls only layers with exactly four, passing the error first.

So the error travels down the same stack, skipping ordinary layers, until something with the four-parameter shape picks it up.
An error handler can answer, or call `next(err)` to pass the error along (for logging and then reporting, say).
If nothing picks it up, the final handler answers 500.

The flip side: `length` is the whole contract.
`(err, req, res) => ...` has three parameters and is an ordinary middleware to Express, and `(...args) => ...` has none.

Rule of thumb: error handlers go last and always declare all four parameters.
Hapi routes errors differently: you throw (usually a Boom error) and the framework turns it into a response, with `onPreResponse` as the one place to reshape errors.
