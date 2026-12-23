Add `params`, a mapping from name to value, to a URL that may already have a query string.

- A key already in the URL takes the new value, in its old position.
- Everything else in the URL is kept as it was, including blank values like `debug=` and any `#fragment`.
- Assume each key appears at most once.

```text
Input:  url = "https://api.test/posts?userId=1#top", params = {"_limit": 3}
Output: "https://api.test/posts?userId=1&_limit=3#top"

Input:  url = "https://api.test/posts?page=1&q=tea", params = {"page": 2}
Output: "https://api.test/posts?page=2&q=tea"
```
