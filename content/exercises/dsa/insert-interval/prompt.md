You are given a list of `[start, end]` intervals that is sorted by start and has no overlaps, and one new interval.
Add the new interval and return the list, still sorted and with no overlaps, merging where intervals overlap or touch.

```text
Input:  intervals = [[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], new interval = [4, 8]
Output: [[1, 2], [3, 10], [12, 16]]

Input:  intervals = [[1, 2], [6, 9]], new interval = [3, 4]
Output: [[1, 2], [3, 4], [6, 9]]

Input:  intervals = [[1, 2], [5, 6]], new interval = [2, 5]
Output: [[1, 6]]
```

Aim for one pass, no sorting.
