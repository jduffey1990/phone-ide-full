`Map.get` returns `undefined` for a total not seen yet, so read counts with `?? 0`.
Use a `Map`, not a plain object: object keys are strings, so a running total of `-1` becomes the key `"-1"` and the bookkeeping gets easy to trip over.
