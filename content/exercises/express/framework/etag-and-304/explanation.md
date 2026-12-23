An `ETag` is a fingerprint of the representation.
The browser stores it with the cached response and sends it back as `If-None-Match` on the next request; when it still matches, the server answers `304 Not Modified` with headers and no body, and the browser uses its cached copy.
That saves the transfer, not the work: the server still built the body to hash it, unless it can derive the tag more cheaply (a row version, an `updated_at`).

The header is a comma-separated list, because a cache can hold several stored versions and ask about all of them at once.
Tags are quoted, and a `W/` prefix marks a weak tag ("semantically equivalent", not byte-identical).
For `If-None-Match` the spec requires weak comparison, which ignores the prefix, and Express itself generates weak ETags by default, so treating `W/"x"` as a mismatch defeats your own caching.

Rule of thumb: let the framework do conditional GETs when it can (Express's `res.json` plus `req.fresh`, Hapi's `h.response().etag()`, which handles `If-None-Match` and 304 for you), and when you hand-roll one, parse the list.
