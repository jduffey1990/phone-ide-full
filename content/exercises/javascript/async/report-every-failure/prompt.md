`loadAll(ids, load)` calls `load(id)` for every id at once and resolves to `{ loaded, failed }`: the values that loaded, in id order, and the ids whose load failed.

One failure must not lose the others.

If `load(n)` resolves to `"item n"` and only 2 fails, `loadAll([1, 2, 3], load)` is `{ loaded: ["item 1", "item 3"], failed: [2] }`.
