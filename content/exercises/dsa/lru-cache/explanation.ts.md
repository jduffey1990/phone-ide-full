`Map.set` on an existing key keeps its position, so the refresh is `delete` followed by `set`.
`map.keys().next().value` reads the first, oldest key without building an array of all of them.
Test presence with `has`: `get` returns `undefined` both for a missing key and for a stored `undefined`.
