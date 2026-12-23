The real `fetch_json` exposes neither status nor headers, so the cache takes a `send(url, headers)` that returns a plain `Response` value, and Run can only show a plain fetch through it.
A `dict` lookup is case-sensitive: `response.headers["ETag"]` misses the lowercase `etag` that HTTP/2 delivers, so compare `key.lower()`.
