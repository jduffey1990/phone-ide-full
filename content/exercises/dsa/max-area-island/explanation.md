Counting islands only needs the flood to mark cells.
Here the flood also has to report back, and the shape of that report is simple: the area reachable from a cell is 0 when the cell is off the grid, water or already visited, and otherwise 1 for the cell itself plus the areas its four neighbors report.

The order of two steps decides whether that sum is right.
Mark the cell visited first, then ask the neighbors.
If you ask first, the neighbor asks back, and the same cell is counted again (or the calls never end).

The sum has to follow every branch.
A plus shape has four arms leaving the center, so a walk that follows one neighbor at a time reports a path length, not an area.

Scan every cell, start a flood at each unvisited land cell, and keep the largest number that comes back.
Each cell is visited once: O(rows x cols) time.

Rule of thumb: when a traversal needs a total, let each call return its own share and add the shares on the way back up.
