Normalize a URL.

Add `https://` if there is no `http://` or `https://` prefix.
Remove a trailing slash from the path.
Return `scheme://host/path`: a query string or fragment is dropped.

```python
normalize_url("example.com/path/")        # 'https://example.com/path'
normalize_url("http://example.com/")      # 'http://example.com'
```
