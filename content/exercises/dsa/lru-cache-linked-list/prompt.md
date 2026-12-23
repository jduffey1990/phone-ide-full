Design a least recently used (LRU) cache with a fixed capacity of at least 1, holding integer keys and values.

- `get(key)` returns the value, or -1 if the key is not there
- `put(key, value)` inserts or updates the value; when a new key takes the cache over capacity, it evicts the least recently used key

Both `get` and `put` count as a use, and each should run in O(1).

Build the recency order yourself, as a doubly linked list, and do not lean on the ordering of the built-in map.
The node class is given in the stub.

```text
capacity 2
put(1, 1)
put(2, 2)
get(1)       returns 1
put(3, 3)    evicts key 2
get(2)       returns -1
```
