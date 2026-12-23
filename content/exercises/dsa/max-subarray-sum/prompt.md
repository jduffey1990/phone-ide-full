Given a non-empty list of integers `nums`, return the largest sum of any contiguous run of them.
The run must hold at least one number.

```text
Input:  nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
Output: 6

Input:  nums = [-3, -2, -5]
Output: -2

Input:  nums = [1]
Output: 1
```

The first answer is the run 4, -1, 2, 1.

The list can hold 100,000 numbers, so aim for one pass.
