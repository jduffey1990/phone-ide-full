Given a list of distinct integers `nums` sorted in ascending order and an integer `target`, return the index of `target` if it is in the list.
If it is not, return the index where it would have to be inserted to keep the list sorted.

```text
Input:  nums = [1, 3, 5, 6], target = 5
Output: 2

Input:  nums = [1, 3, 5, 6], target = 2
Output: 1

Input:  nums = [1, 3, 5, 6], target = 7
Output: 4

Input:  nums = [1, 3, 5, 6], target = 0
Output: 0
```

The list can hold 100,000 numbers, and the tests count how many of them you look at: it must be a few dozen at most.
