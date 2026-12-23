`publicUser(user)` returns the user without its `password` key.

The original `user` still has its password afterward.

`publicUser({ id: 1, name: "Ada", password: "x" })` is `{ id: 1, name: "Ada" }`.
