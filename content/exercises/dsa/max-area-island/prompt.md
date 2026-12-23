`grid` is a grid of integers: 1 is land and 0 is water.
An island is a group of land cells connected up, down, left or right, not diagonally.
Its area is the number of cells in it.

Return the area of the largest island, or 0 when there is no land.
The grid has at least one row and one column, and you may change it.

```text
Input:  [[1, 1, 0, 0],
         [1, 0, 0, 1],
         [0, 0, 1, 1]]
Output: 3

Input:  [[0, 1, 0],
         [1, 1, 1],
         [0, 1, 0]]
Output: 5

Input:  [[0, 0],
         [0, 0]]
Output: 0
```
