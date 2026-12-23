Finish the cache in the stub so that it holds at most `capacity` entries.

- `get` returns the value, or the language's "nothing" for a missing key, and counts as a use
- `set` stores the value and counts as a use
- when a `set` takes the cache over capacity, drop the entry that was used least recently

```text
capacity 2
set("a", 1)
set("b", 2)
get("a")       returns 1, and "a" is now the most recent
set("c", 3)    drops "b"
get("b")       returns nothing
```

Both operations should be O(1).
