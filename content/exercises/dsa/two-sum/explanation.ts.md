`Map.get` returns `undefined` for a missing key, and a found index can be `0`.
So test the result with `!== undefined` (or use `has`): a plain truthiness check throws away any pair that starts at index 0.
