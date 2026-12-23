Shirt sizes order `XS < S < M < L < XL`.
`Size('S') < Size('M')` works, and even `>` works, but `Size('M') <= Size('M')` raises `TypeError`.

Support all six comparisons without writing the missing methods by hand.
