`Accept` is the client's list of media types it can handle, comma-separated, each with optional parameters like `;q=0.9`.
The server walks the list, picks the first type it can produce, and falls back to 406 when there is none.
(Real negotiation also sorts by `q`; this exercise keeps list order to stay on one idea.)

The part people forget is `Vary: Accept`.
A CDN or browser cache keys responses by URL; without `Vary`, the CSV answer to one client can be served from cache to the next client, which asked for JSON.
`Vary` adds the named request headers to the cache key.

Rule of thumb: when a response depends on a request header, name that header in `Vary`.
Express's `res.format({ json, "text/csv": ... })` does the walk, the 406, and the `Vary` for you; Hapi leaves it to `@hapi/accept`'s `mediaType` plus your own `.vary("accept")`.
