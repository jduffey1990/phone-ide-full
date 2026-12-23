A list of distinct integers was sorted in ascending order and then rotated: some number of elements were moved from the front to the back, keeping their order.
`[0, 1, 2, 4, 5, 6, 7]` rotated by four becomes `[4, 5, 6, 7, 0, 1, 2]`.
The rotation may also be by zero, which leaves the list sorted.

Given the rotated list `nums`, which is never empty, return its smallest element.

```text
Input:  [3, 4, 5, 1, 2]
Output: 1

Input:  [4, 5, 6, 7, 0, 1, 2]
Output: 0

Input:  [11, 13, 15, 17]
Output: 11
```

The list can hold 100,000 numbers, and the tests count how many of them you look at: it must be a few dozen at most.
