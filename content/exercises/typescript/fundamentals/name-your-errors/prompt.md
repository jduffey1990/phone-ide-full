`NotFoundError` needs two fixes.

- `String(new NotFoundError("user 7"))` should be `"NotFoundError: user 7 not found"`
- every instance should carry `status` `404`

`instanceof NotFoundError` and `instanceof Error` must both stay `true`.
