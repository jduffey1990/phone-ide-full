Columnar JSON sends each field as its own array, which is compact for time series: row `i` is the `i`th element of every array.
That only works if every array has the same length.

`zip` stops at the shortest input without complaint.
If the server truncates one column, or you fetched two variables with different resolutions, `zip` hands back fewer rows and the rest of the data quietly disappears.
`zip(..., strict=True)` (Python 3.10) raises `ValueError` as soon as one input runs out before the others.

The null filter is `temp is not None`, not `if temp`, because `0.0` is falsy and a freezing hour is not missing data.

Rule of thumb: when lengths must match, say so with `strict=True`; when a value can be zero, test for `None` explicitly.
