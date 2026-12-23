Given a list of integers `nums`, return the length of its longest strictly increasing subsequence.
A subsequence keeps the original order but can skip items.

```text
Input:  nums = [10, 9, 2, 5, 3, 7, 101, 18]
Output: 4

Input:  nums = [7, 7, 7, 7]
Output: 1

Input:  nums = []
Output: 0
```

One subsequence behind the first answer is 2, 3, 7, 18.

Aim for O(n log n).
