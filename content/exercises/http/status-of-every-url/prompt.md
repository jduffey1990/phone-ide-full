Check a list of URLs, all at the same time, and return one `[url, status]` pair per URL in the order the URLs were given.

You are handed an async function that returns the status code for one URL, so tests can pass a fake.
When that call fails for a URL, its status is `null` and every other URL still gets its answer.

```text
Input:  urls = ["/a", "/down", "/b"], where the call for "/down" fails
Output: [["/a", 200], ["/down", null], ["/b", 200]]
```
