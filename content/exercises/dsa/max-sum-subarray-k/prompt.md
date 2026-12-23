Given a list of integers `nums` and an integer `k`, return the largest sum of any `k` elements that sit next to each other.

`k` is at least 1 and at most the length of the list.
The numbers can be negative.

```text
Input:  nums = [2, 1, 5, 1, 3, 2], k = 3
Output: 9

Input:  nums = [2, 3, 4, 1, 5], k = 2
Output: 7

Input:  nums = [-1, -2, -3, -4], k = 2
Output: -3
```

The first answer is 5 + 1 + 3.

The list can hold 100,000 numbers with `k` in the tens of thousands, so summing every window from scratch is too slow.
