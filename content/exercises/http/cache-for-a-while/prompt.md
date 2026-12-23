Write the cache's `get`: return the parsed JSON for a URL, reusing an earlier result for the same URL while it is younger than `ttl`.

- At exactly `ttl` old an entry is stale and is fetched again.
- A failed fetch is not cached: the error reaches the caller, and the next call tries again.
- Any JSON value can be cached, including `[]`, `0` and `null`.

The clock function handed to the cache returns the current time, in the same unit as `ttl`.
In TypeScript and JavaScript the cache is handed a function that works like `fetch`, so an error status must fail with an error whose message is `HTTP <status>`.
