Given a list of intervals, each a `[start, end]` pair, merge every group of overlapping intervals into one and return the result sorted by start.

Intervals that only touch, one ending where the next begins, count as overlapping.
The input is in no particular order, and it must be left unchanged.

```text
Input:  [[1, 3], [2, 6], [8, 10], [15, 18]]
Output: [[1, 6], [8, 10], [15, 18]]

Input:  [[1, 4], [4, 5]]
Output: [[1, 5]]

Input:  [[1, 10], [2, 3]]
Output: [[1, 10]]
```

There can be 10,000 intervals.
