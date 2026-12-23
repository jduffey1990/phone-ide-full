There are `n` courses, numbered 0 to n - 1.
Each pair `[course, needs]` in `prereqs` means `needs` must be taken before `course`.

Return an order that takes every course once, each after all of its prerequisites.
Any valid order is accepted.
Return an empty list if no such order exists.

```text
Input:  n = 4, prereqs = [[1, 0], [2, 0], [3, 1], [3, 2]]
Output: [0, 1, 2, 3]    ([0, 2, 1, 3] is also accepted)

Input:  n = 3, prereqs = [[0, 1], [1, 2], [2, 0]]
Output: []
```

Chains can be thousands of courses long.
