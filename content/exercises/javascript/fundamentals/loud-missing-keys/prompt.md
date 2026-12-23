`strict(obj)` returns an object that reads like `obj`, except that reading a key `obj` does not have throws an `Error` that names the key.

- `strict({ port: 80 }).port` is `80`
- `strict({ port: 80 }).prot` throws, and the message mentions `prot`
- `strict({ tls: undefined }).tls` is `undefined`: the key exists, its value just happens to be undefined

Writes go straight through to `obj`.
