`res.ok` is true only for 200 to 299, so a 304 has `ok` set to `false`: the 304 branch must come before `if (!res.ok) throw`.
Do not call `res.json()` on a 304, its body is empty.
`res.headers.get("ETag")` is case-insensitive and returns `null` when the header is absent.

In a browser the HTTP cache does this for you on ordinary fetches.
Doing it by hand matters on servers, with `cache: "no-store"`, and against APIs whose `ETag` header is not exposed to scripts by CORS.
