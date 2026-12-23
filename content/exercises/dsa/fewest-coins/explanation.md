Any way of paying `total` ends with some last coin `c`, and what comes before it is a way of paying `total - c`.
So `best[total] = 1 + min(best[total - c])` over the coins that fit.

Filling `best` from 0 upward means every `best[total - c]` is already final when it is read.
`amount + 1` works as "impossible" because no real answer can use more coins than the amount (even all 1s use exactly `amount`), and it keeps the arithmetic integer.

Greedy, taking the largest coin that fits, happens to be optimal for US coins but not in general: with `[1, 3, 4]` it pays 6 as `4 + 1 + 1`.
The table considers every last coin at every amount, so it cannot be misled.

O(amount x number of coins) time, O(amount) space.

Rule of thumb: "fewest items to reach a total" is a 1D table indexed by the total; check whether greedy is actually safe before using it.
