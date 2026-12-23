`new URL(url)` parses the text, and its `searchParams` is a live view of the query: changing it changes what `toString()` returns.
`searchParams.set` replaces the value in place or appends a new pair; `append` would always add a second pair for a key that is already there.

`new URL("https://api.test")` serializes with a trailing slash, because an empty path is normalized to `/`.
