An array is an object with integer-like keys plus a `length`.
`new Array(3)` sets `length` to 3 and creates no keys at all: the three slots are holes.

The array methods from before ES2015 (`map`, `forEach`, `filter`, `reduce`) check `index in array` before visiting each index and skip holes.
So `map` never calls your callback and returns another array of three holes.

`Array.from` reads every index from `0` to `length - 1` (a hole reads as `undefined`) and creates a real element for each.
`[...Array(n).keys()]` and `Array(n).fill(0)` also fill the holes.

Rule of thumb: never `new Array(n)` followed by `map`.
Use `Array.from({ length: n }, fn)`.
