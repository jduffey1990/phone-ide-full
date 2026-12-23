Many APIs paginate with a `Link` response header:

```text
<https://api.test/issues?page=2>; rel="next", <https://api.test/issues?page=9>; rel="last"
```

Given the header's value, return the URL marked `rel="next"`, or `null` when there is none (the last page) or no header at all (`null` or an empty string).
URLs can contain commas, as in `?labels=bug,ui`.

```text
Input:  "<https://api.test/issues?page=2>; rel=\"next\", <https://api.test/issues?page=9>; rel=\"last\""
Output: "https://api.test/issues?page=2"

Input:  "<https://api.test/issues?page=8>; rel=\"prev\""
Output: null
```
