`connect(options)` returns `"host:port"`, using `localhost` and `5432` for anything not given.

- `connect()` is `"localhost:5432"`
- `connect({ port: 6000 })` is `"localhost:6000"`
- `connect({ port: 0 })` is `"localhost:0"`

Do it in the parameter list.
