`Map.get` returns `undefined` for a character not seen yet, and a real last index can be `0`.
Test with `!== undefined` (or `has`): a truthiness check treats a character last seen at index 0 as never seen.
