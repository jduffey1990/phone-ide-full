Given a list of integers `numbers` sorted in ascending order and an integer `target`, return the positions of the two numbers that add up to `target`.

Positions count from 1, not 0.
Exactly one pair works, and an element cannot be paired with itself.
Return the smaller position first.

```text
Input:  numbers = [2, 7, 11, 15], target = 9
Output: [1, 2]

Input:  numbers = [2, 3, 4], target = 6
Output: [1, 3]

Input:  numbers = [-1, 0], target = -1
Output: [1, 2]
```

The list can hold 100,000 numbers, and the sorted order is there to be used: aim for one pass with no extra storage.
