An async generator is a generator whose `next()` returns a promise.
`for await` calls `next()`, awaits it, runs the loop body, and only then calls `next()` again.
Between those calls the generator is frozen at its last `yield`, so the `await fetchPage(...)` for page two does not run until the consumer has taken every item of page one and asked for one more.

`yield* page.items` hands the page's items out one by one.
A `break` in the consumer calls the generator's `return()`, which ends it at the paused `yield`; the next fetch is never reached.

Collecting everything into an array first would fetch every page up front, even for a caller that only wanted the first match.

Rule of thumb: paginated APIs and streams want async generators.
The consumer decides how much to read, and the producer fetches exactly that much.
