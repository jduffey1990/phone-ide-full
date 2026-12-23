Count a 1 as +1 and a 0 as -1, and keep a running total, the balance.
The run from just after position `j` up to position `i` is balanced exactly when the balance after `i` equals the balance after `j`: whatever was added in between summed to zero.

So the question at each position becomes "how far back did I first see this balance?".
A map from balance to the first index where it appeared answers that in O(1).

Storing only the first index matters.
A later index for the same balance can only give a shorter run, so overwriting it would lose the longest answer.
Record a balance when it is new, and only measure when it has been seen before.

Seed the map with balance 0 at index -1.
That stands for the empty prefix before index 0.
Without it, a run that starts at the very beginning is never counted, and `[0, 1]` reports 0.

A sliding window does not work here: widening an unbalanced window can balance it again, so there is no rule for when to move the left edge.

O(n) time and O(n) space for the map, against O(n^2) for checking every pair of positions.

Rule of thumb: "subarray whose sum is X" becomes "two prefix sums that differ by X"; store first positions to find the longest, counts to count them.
