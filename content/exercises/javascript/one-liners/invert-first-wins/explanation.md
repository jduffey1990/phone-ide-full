`Object.fromEntries` assigns the pairs in order, and assigning an existing key overwrites it, so the last pair for a key is the one you see.
Reversing the entries first makes the first original key the last write.

`reverse` mutates, but only the temporary array `Object.entries` just made, so nothing outside is touched.

Keys are always strings, so a value of `1` becomes the key `"1"`, and two values that differ only by type collapse into one.
Invert into a Map when that matters.

Rule of thumb: when building a lookup from a list, decide whether first or last should win, and make the code say it.
