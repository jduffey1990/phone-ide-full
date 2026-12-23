`[prev, curr] = [curr, prev + curr]` slides the window with no temporary: the array on the right is built before either variable is assigned.
A `number` is exact only up to `Number.MAX_SAFE_INTEGER` (about 9 x 10^15), which this count passes at `n = 78`.
Beyond that, use `BigInt`.
