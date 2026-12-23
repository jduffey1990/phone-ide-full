There are n cities, numbered 0 to n - 1.
You are given an n by n matrix of 0s and 1s: a 1 in row i, column j means city i and city j are directly connected.
The matrix is symmetric, and every city is connected to itself.

A province is a group of cities connected to each other directly or through other cities.
Return the number of provinces.

```text
Input:  [[1, 1, 0],
         [1, 1, 0],
         [0, 0, 1]]
Output: 2

Input:  [[1, 0, 0],
         [0, 1, 0],
         [0, 0, 1]]
Output: 3
```
