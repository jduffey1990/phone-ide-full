`fetch` resolves for every status, so a 503 arrives as a normal `Response` with `ok` set to `false`, and nothing is thrown that a `catch` could retry on.
The decision has to be made on `res.status`.
A response whose body you are not going to read can simply be dropped before the next try.
