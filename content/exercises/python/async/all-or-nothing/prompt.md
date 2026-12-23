`fetch_all` needs every fetch to succeed; if one fails, the batch is useless.
When they all succeed, it returns the results in the order of `ids`.

Right now the error does come out, but the other fetches keep running in the background, still using connections.
Change it so that when one fetch fails, the others are stopped before the error reaches the caller.

The error may come out on its own or wrapped in an `ExceptionGroup`.
