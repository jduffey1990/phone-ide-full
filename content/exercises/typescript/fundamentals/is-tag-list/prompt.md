Return `true` only when `value` is an array whose every item is a string.

- `["ts", "node"]` is `true`
- `[]` is `true`
- `["ts", 3]` is `false`
- `"ts"` is `false`

Callers rely on it: after a `true`, they use the value as `string[]`.
