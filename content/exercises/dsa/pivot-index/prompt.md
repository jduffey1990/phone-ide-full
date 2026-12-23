Given a list of integers `nums`, return the leftmost index where the sum of everything before it equals the sum of everything after it.

The element at the index itself is on neither side.
A side with no elements sums to 0.
Return -1 when no index works, including for an empty list.

```text
Input:  nums = [1, 7, 3, 6, 5, 6]
Output: 3

Input:  nums = [1, 2, 3]
Output: -1

Input:  nums = [2, 1, -1]
Output: 0
```

In the first example, 1 + 7 + 3 on the left equals 5 + 6 on the right.

The list can hold 100,000 numbers, so aim for better than re-adding both sides at every index.
