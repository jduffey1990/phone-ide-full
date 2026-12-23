`cache_key` builds the cache key for a per-user view whose output depends on the query parameters.
Three bug reports about it:

1. `?a=1&b=2` and `?b=2&a=1` never share a cache entry.
2. The cache server rejects keys with spaces or over 250 characters, so `?q=new york` always misses.
3. `{"q": "x&sort=new"}` and `{"q": "x", "sort": "new"}` get the same key, so one search shows the other's results.

Fix all three.
The key must stay the same for equal inputs and must still change with the user.
