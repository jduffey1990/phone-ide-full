Return a new object with just the listed keys from `obj`.

`pick({ id: 1, name: "ann", email: "a@x" }, ["id", "name"])` is `{ id: 1, name: "ann" }`.

A listed key the object does not have must not appear in the result at all. One line.
