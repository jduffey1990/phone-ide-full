Return the URL of one user: `https://jsonplaceholder.typicode.com/users/<id>`.

The id comes from a form, so it can contain anything.
It must stay one path segment.

```text
Input:  id = "7"
Output: "https://jsonplaceholder.typicode.com/users/7"

Input:  id = "a/b"
Output: "https://jsonplaceholder.typicode.com/users/a%2Fb"

Input:  id = "a b"
Output: "https://jsonplaceholder.typicode.com/users/a%20b"
```

Run fetches user `1`.
The response is an object with `name`, `username`, `email`, and more.
