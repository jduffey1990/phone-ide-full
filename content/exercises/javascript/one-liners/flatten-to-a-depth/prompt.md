`flatten(items, depth = 1)` removes `depth` levels of nesting.

- `flatten([1, [2, [3, [4]]]])` is `[1, 2, [3, [4]]]`
- `flatten([1, [2, [3, [4]]]], 2)` is `[1, 2, 3, [4]]`
- `flatten([1, [2, [3, [4]]]], Infinity)` is `[1, 2, 3, 4]`
