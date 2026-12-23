GET `url` and return the first response that is not worth retrying.

- A `429` or any `5xx` is worth retrying.
- Every other status, a `404` included, is returned at once.

In Python the request is made with the async function you are handed: called with the URL, it returns a response with a `status`.

`delays` lists the wait before each retry: `delays[0]` before the second try, `delays[1]` before the third, and so on.
Wait by calling the `sleep` function you are given with that value.
When the delays run out, return the last response as it is, with no wait after it.

```text
Statuses: 503, 503, 200   delays = [1, 2, 3]
Result:   the 200, after waiting 1 and then 2
```
