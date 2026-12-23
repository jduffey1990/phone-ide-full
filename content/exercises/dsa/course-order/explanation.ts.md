The order being built can be its own queue: push courses as they become free and walk the array with an index.
That avoids `Array.shift()`, which is O(n) per call.
`new Array(n).fill([])` puts the same array in every slot; use `Array.from({ length: n }, () => [])` for one list per course.
