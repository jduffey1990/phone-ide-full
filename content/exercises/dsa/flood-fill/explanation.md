Read the starting pixel's color before changing anything: that original color is the test every other pixel has to pass.
From a pixel, repaint it, then look at its four neighbors and move into each one that is inside the grid and still holds the original color.

There is no separate visited set.
A repainted pixel no longer holds the original color, so the same test that finds the region also refuses to enter a pixel twice.

That trick has one hole.
When the new color equals the original, repainting changes nothing, a painted pixel still passes the test, and the fill bounces between two neighbors forever.
The image is already the answer in that case, so return it before starting.

Each pixel in the region is painted once and each of its four neighbors is looked at once: O(rows x cols) time in the worst case.

Rule of thumb: on a grid, let the write you were going to make anyway double as the visited mark, then check the case where that write is a no-op.
