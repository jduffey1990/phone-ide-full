`value is string[]` is erased by type stripping.
At runtime the guard is an ordinary function returning a boolean, and the compiler takes that boolean as proof: after `if (isTagList(x))` it treats `x` as `string[]` with no further checks.
If the body only checks `Array.isArray`, a `["ts", 3]` slips through and some later `tag.toUpperCase()` throws far from the cause.

`Array.isArray` is the right array test: it is true for real arrays only, and unlike `instanceof Array` it works across realms (iframes, workers).
`every` returns `true` for an empty array, which matches the type: `[]` is a perfectly good `string[]`.

Rule of thumb: a type guard is a promise you make to the compiler, so check everything the type claims, down to the elements.
