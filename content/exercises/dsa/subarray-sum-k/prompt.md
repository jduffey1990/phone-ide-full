Given a list of integers `nums` and an integer `k`, return how many subarrays sum to exactly `k`.

A subarray is a contiguous, non-empty piece of the list.
Subarrays at different positions count separately, even when they hold the same values.
The numbers can be negative or zero.

```text
Input:  nums = [1, 1, 1], k = 2
Output: 2

Input:  nums = [1, 2, 3], k = 3
Output: 2

Input:  nums = [1, -1, 0], k = 0
Output: 3
```

In the second example the two subarrays are [1, 2] and [3].

The list can hold 50,000 numbers, so aim for better than checking every start and end.
