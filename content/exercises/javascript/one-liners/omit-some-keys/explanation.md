`const copy = obj` copies the reference, not the object: both names point at the same memory, so `delete copy[k]` deletes from the caller's object.

`Object.entries` reads the own enumerable properties into a fresh array of pairs; `filter` builds another array; `Object.fromEntries` allocates a new object from what is left.
The original is only ever read.

Rule of thumb: entries, transform, fromEntries is the object version of `map` and `filter`.
For a long list of keys, make it a Set so each check is constant time.
