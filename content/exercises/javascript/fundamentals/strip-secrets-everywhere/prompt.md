`toWire(value)` returns the JSON text for `value` with every `password` and `token` property left out, however deeply nested.

`toWire({ name: "a", auth: { token: "t", scope: "r" } })` is `'{"name":"a","auth":{"scope":"r"}}'`.

`value` itself is not changed.
