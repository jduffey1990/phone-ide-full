An API lists its entries a page at a time at `https://api.test/entries?limit=L&offset=O`:

```json
{"count": 500, "results": [{"name": "id labore ex et quam laborum"}]}
```

Return every name, in order.
Fetch the first page (offset 0) on its own, then all the remaining pages at once.
Make no request for a page that would be empty: a count of 200 at 100 per page is exactly 2 requests.

Run does this against a real list of 500 comments.
That API answers with a bare list, so the function below yours wraps each answer in the page shape above.
There is nothing to change in it.
