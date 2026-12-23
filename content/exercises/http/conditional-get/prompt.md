Write the cache's `get`, which returns the body for a URL and avoids downloading a body it already holds:

- When it holds an ETag for the URL, it sends it in an `If-None-Match` request header.
- A `304` means "unchanged": return the stored body.
- A `200` returns the new body, and if the response has an `ETag` header, the ETag and body are stored for next time, replacing what was there.
- Any other status fails with an error whose message contains the status code, and stores nothing.

Header names from the server may be in any letter case (`ETag` or `etag`).
In Python the cache is handed an async send function instead of a fetch: called with the URL and a mapping of request headers, it returns a response with `status`, `headers` and `body`.
