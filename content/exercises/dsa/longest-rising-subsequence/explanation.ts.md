There is no built-in binary search, so write the lower-bound loop by hand: keep `lo` and `hi` as a half-open range, and move `lo` past the middle only when the middle tail is less than `x`.
`findIndex` would give the same answer with a linear scan, which brings the whole thing back to O(n^2).
