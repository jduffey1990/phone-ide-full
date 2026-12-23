`sendWithEtag(req, res, body, hash)` answers a GET with `body` as JSON, tagged with `ETag: "<hash>"`, where `hash(text)` hashes the JSON text.

When the request's `If-None-Match` matches that tag, answer `304` with no body instead (`res.status(304).end()`).

Right now only an exact, single tag gets its 304.
Clients can also send:

- several tags: `"a", "b"`
- a weak tag, `W/"a"`, which counts as a match
- `*`, which matches anything
