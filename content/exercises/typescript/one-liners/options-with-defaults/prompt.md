Build `host:port` from an options object. Missing options default to `localhost` and `5432`.

- `address()` is `"localhost:5432"`
- `address({ port: 6543 })` is `"localhost:6543"`
- `address({ host: "db", port: 0 })` is `"db:0"`

Move the defaults into the parameter list, so the body is one line.
