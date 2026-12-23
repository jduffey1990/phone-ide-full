`image` is a grid of integer pixel colors.
Starting from the pixel at row `sr`, column `sc`, repaint that pixel and every pixel connected to it that has the same color as the starting pixel, using the new color.
Pixels connect up, down, left and right, not diagonally.

Return the image.
Changing it in place is fine.

```text
Input:  image = [[1, 1, 1], [1, 1, 0], [1, 0, 1]], sr = 1, sc = 1, new color = 2
Output: [[2, 2, 2], [2, 2, 0], [2, 0, 1]]

Input:  image = [[0, 0, 0], [0, 0, 0]], sr = 0, sc = 0, new color = 0
Output: [[0, 0, 0], [0, 0, 0]]
```

In the first example the bottom-right 1 keeps its color: it touches the filled region only at a corner.
