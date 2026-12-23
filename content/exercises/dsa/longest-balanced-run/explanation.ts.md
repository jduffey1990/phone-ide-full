`Map.get` returns `undefined` for a balance not seen yet, and a stored first index can be `0`.
Test with `!== undefined` (or `has`): a truthiness check treats a balance first seen at index 0 as never seen.
