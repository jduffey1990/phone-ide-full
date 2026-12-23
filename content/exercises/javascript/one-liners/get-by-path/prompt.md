`getPath(obj, path, fallback)` reads a dotted path like `"user.tags.0"`, where a number is an array index.

It returns `fallback` when the path leads nowhere, and never throws.
Real values, including `0`, `false`, `""`, and `null`, come back as they are.

`getPath({ user: { tags: ["a"] } }, "user.tags.0", "?")` is `"a"`.
