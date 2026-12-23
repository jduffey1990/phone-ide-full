`Object.entries(obj)` allocates an array of `[key, value]` pairs for the object's own enumerable string keys, in property order.
`map` turns that into a new array of pairs, and `Object.fromEntries` walks it and defines each pair as a property on a brand new object.
Nothing along the way writes to `obj`, so the input is untouched.

Key order survives the round trip because entries come out in property order and fromEntries inserts them in that order.

Rule of thumb: entries, then any array method, then fromEntries.
The same shape gives you filter-by-value, rename-keys, and invert, each in one line.
