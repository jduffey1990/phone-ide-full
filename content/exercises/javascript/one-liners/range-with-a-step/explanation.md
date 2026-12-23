`(end - start) / step` is how many steps fit, as a fraction: 10 in threes is 3.33, and the partial step still starts a value, so round up to 4.
With a negative step both the distance and the step are negative, so the count comes out positive.
When the step points away from `end`, the count is negative, and `Math.max(0, ...)` makes it empty.

Each value is `start + i * step`, computed from the index.
Adding `step` to a running total would accumulate floating point error with fractional steps; multiplying does not.

Rule of thumb: count first, then generate by index.
