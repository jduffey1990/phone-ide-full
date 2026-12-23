Requests to paths under `/api/` need a valid key in the `X-Api-Key` header.
Without one they get a `401` response.

Some API views write to the database, so for a refused request the view must not run at all.
Paths outside `/api/` pass through untouched.

`request.path` is the path, `request.headers` a dict.
