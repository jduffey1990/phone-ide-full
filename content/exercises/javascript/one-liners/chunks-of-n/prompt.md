`chunk(items, size)` splits `items` into lists of `size`, with a shorter last list when they do not divide evenly.

- `chunk([1, 2, 3, 4, 5], 2)` is `[[1, 2], [3, 4], [5]]`
- `chunk([], 3)` is `[]`
