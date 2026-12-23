Keep a list `tails`, where `tails[k]` is the smallest number that can end a rising subsequence of length `k + 1` among the numbers seen so far.
A smaller tail is always at least as good, because more future numbers can extend it.

Those tails are strictly increasing: a length-3 subsequence contains a length-2 one with a smaller end.
So for each new `x`, a binary search finds the first tail that is greater than or equal to `x`.
If there is none, `x` extends the longest subsequence and is appended.
Otherwise `x` replaces that tail: it ends a subsequence of the same length with a smaller number.

`tails` is not itself a subsequence of the input (the order can be scrambled); only its length is meaningful.

Searching for the first tail `>= x`, not the first tail `> x`, is what makes it strict.
With `>`, an equal `x` lands after its twin and gets appended, so `[7, 7, 7]` would report 3.

O(n log n) time, O(n) space.
The O(n^2) table, where each position holds one more than the best earlier position with a smaller number, is the easier first answer in an interview.

Rule of thumb: when you only need a length, keep the best "frontier" per length and search it.
