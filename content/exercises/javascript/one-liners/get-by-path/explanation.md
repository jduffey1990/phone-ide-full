The reduce carries the current node and steps one key at a time.
`node?.[key]` reads the key when the node exists and short-circuits to `undefined` when it is `null` or `undefined`, so a missing step falls through every later step instead of throwing.
Array indexes need nothing special: `arr["1"]` is `arr[1]`, because array indexes are string keys.

`??` would replace `null` with the fallback, and `||` would also replace `0`, `false`, and `""`.
Comparing with `undefined` only is what lodash's `get` does: a stored `null` is an answer.

Rule of thumb: pick the narrowest test for "missing", and say which one in the function's comment.
