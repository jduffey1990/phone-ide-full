Look up a user at `https://jsonplaceholder.typicode.com/users/<id>`.

- Found: return the parsed user.
- `404`: return `null`, the user simply does not exist.
- Any other error status is a real failure and must still raise an error that carries the status.

How the HTTP function you are given reports a status depends on the language.
In Python it returns the parsed JSON, or raises a `FetchError` with a `.status` for a non-2xx answer.
In TypeScript and JavaScript it works like `fetch`: it resolves with a `Response` for every status.
Tests pass a fake one; Run uses the real one.
