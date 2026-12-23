Keep a running total as you walk the list.
The sum of the subarray from just after position `j` up to position `i` is the total at `i` minus the total at `j`.
So that subarray sums to `k` exactly when the total at `j` was the current total minus `k`.

That turns the question at each position into a lookup: how many earlier positions had a running total of `current - k`?
Each one is the start of a different subarray ending here.
Keep a map from running total to how many times it has occurred, and add that count to the answer at every step.

It has to be a count, not a yes or no.
With zeros or negatives the same total can occur many times, and each occurrence is its own subarray: `[0, 0, 0]` with `k = 0` has six.

Seed the map with the total 0 occurring once.
That stands for the empty prefix before the first element, and without it no subarray that starts at index 0 is ever counted.

Look up before you record the current total.
With `k = 0` the lookup asks for the current total itself, and recording first would count the empty subarray at every position.

A sliding window does not work here.
It relies on the sum only growing as the window widens, and a negative number breaks that.

One pass, O(n) time and O(n) space for the map, against O(n^2) for every start and end.

Rule of thumb: "subarray whose sum is X" becomes "two prefix sums that differ by X"; store counts to count them, first positions to find the longest.
