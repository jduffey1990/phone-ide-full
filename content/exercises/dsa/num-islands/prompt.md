`grid` is a list of rows, and each cell is the string `"1"` (land) or `"0"` (water).
An island is a group of land cells connected up, down, left or right, not diagonally.
Everything outside the grid is water.

Return the number of islands.

```text
Input:  [["1", "1", "0", "0", "0"],
         ["1", "1", "0", "0", "0"],
         ["0", "0", "1", "0", "0"],
         ["0", "0", "0", "1", "1"]]
Output: 3

Input:  [["1", "0"],
         ["0", "1"]]
Output: 2

Input:  []
Output: 0
```

The grid can be 200 by 200 and entirely land.
