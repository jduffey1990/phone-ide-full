A list of distinct integers was sorted in ascending order and then rotated: some number of elements were moved from the front to the back, keeping their order.
`[0, 1, 2, 4, 5, 6, 7]` rotated by four becomes `[4, 5, 6, 7, 0, 1, 2]`.
The rotation may also be by zero.

Given the rotated list `nums` and an integer `target`, return the index of `target` in `nums`, or -1 if it is not there.

```text
Input:  nums = [4, 5, 6, 7, 0, 1, 2], target = 0
Output: 4

Input:  nums = [4, 5, 6, 7, 0, 1, 2], target = 3
Output: -1

Input:  nums = [1], target = 0
Output: -1
```

The list can hold 100,000 numbers, and the tests count how many of them you look at: it must be around a hundred at most.
