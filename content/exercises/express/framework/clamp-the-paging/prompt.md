`parsePaging` sets `req.page = { limit, offset }` from `req.query`, then always calls `next()`: bad paging falls back to safe values rather than erroring.

- `limit` is a whole number from 1 to 100: default `20`, anything above 100 becomes `100`, `0` becomes `1`.
- `offset` is a whole number from 0: default `0`.
- Anything that is not plainly a whole number, like `"abc"`, `"10abc"`, `"2.5"`, `"-3"`, or an array from `?limit=1&limit=2`, gets the default.

`wholeNumber` is yours to write, or not.
