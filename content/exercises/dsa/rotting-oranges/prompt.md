Each cell of `grid` is 0 (empty), 1 (a fresh orange) or 2 (a rotten orange).
Every minute, each fresh orange that is next to a rotten one (up, down, left or right) becomes rotten.

Return the number of minutes until no fresh orange is left, or -1 if some fresh orange can never rot.
The grid has at least one row and one column, and you may change it.

```text
Input:  [[2, 1, 1],
         [1, 1, 0],
         [0, 1, 1]]
Output: 4

Input:  [[2, 1, 1],
         [0, 1, 1],
         [1, 0, 1]]
Output: -1

Input:  [[0, 2]]
Output: 0
```

In the second example the bottom-left orange has no neighbor that can ever rot it.
