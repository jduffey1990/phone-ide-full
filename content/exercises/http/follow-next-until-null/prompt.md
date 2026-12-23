An API lists comments a page at a time, and each page looks like this:

```text
{"next": "https://api.test/comments?cursor=b2",
 "results": [{"name": "id labore ex et quam laborum"}]}
```

Starting at `url`, collect every `name` across pages, in order, until `next` is `null`.
A page can come back with no results but still have a `next` (servers that filter after paging do this), so keep going.

Run follows the last three pages of a real list of 500 comments.
That API answers with a bare list, so the function below yours wraps each answer in the page shape above.
There is nothing to change in it.
