Build the body for a PATCH request: the fields of `after` whose value differs from `before`.
Both are flat mappings from field name to a string, number, boolean or `null`.

A field that changed to `null`, `0`, `false`, or `""` is a real change and must be sent.
A field that only exists in `after` is new, so it is sent too.

```text
Input:  before = {"title": "a", "views": 5}, after = {"title": "a", "views": 0}
Output: {"views": 0}

Input:  before = {"title": "a"}, after = {"title": "a", "due": null}
Output: {"due": null}
```

Run patches post 1 on `https://jsonplaceholder.typicode.com/posts/1`, which echoes back the updated post.
