`mat` is a grid of 0s and 1s that holds at least one 0.
Return a grid of the same shape where each cell is the distance from that cell to the nearest 0.

Distance is counted in steps up, down, left or right, so a 0 is at distance 0 from itself.

```text
Input:  [[0, 0, 0],
         [0, 1, 0],
         [1, 1, 1]]
Output: [[0, 0, 0],
         [0, 1, 0],
         [1, 2, 1]]

Input:  [[0, 1, 1, 1, 0]]
Output: [[0, 1, 2, 1, 0]]
```

The grid can be 100 by 100 with a single 0, so aim for better than one search per cell.
