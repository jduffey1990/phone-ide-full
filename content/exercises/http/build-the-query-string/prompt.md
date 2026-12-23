Given `base`, a URL with no query string, and `params`, a mapping from name to value, return the full URL with `params` as its query string.

- Values come from user input and may contain `&`, `=`, `#`, or spaces. The server must read back exactly what went in.
- A parameter whose value is `null` is optional and not set: leave it out.
- `0` and `""` are real values and are sent.
- With nothing left to send, return `base` unchanged, with no `?`.

```text
Input:  base = "https://api.test/search", params = {"q": "boat", "sort": null, "page": 0}
Output: "https://api.test/search?q=boat&page=0"

Input:  base = "https://api.test/search", params = {"sort": null}
Output: "https://api.test/search"
```
