Your backoff is a guess about when the server will recover.
`Retry-After` is the server telling you: a rate limiter knows exactly when your window resets, and a server in maintenance knows when it comes back.
Using the hint means fewer wasted retries, and no early ones that would count against your quota again.

Three details decide whether the hint is read correctly.

HTTP header names are case-insensitive by spec, and HTTP/2 and HTTP/3 send them all lowercase on the wire, so a lookup that only matches `Retry-After` exactly misses what most servers send today.

Header values are text.
`Retry-After: 0` is a real value meaning "now", so the test for "is the header there" must not be a truthiness test on the number.

The cap still applies to the server's number: a misconfigured server saying 3600 should not stall a request handler for an hour.

Rule of thumb: honor `Retry-After` when present, fall back to capped exponential backoff, and read headers case-insensitively.
