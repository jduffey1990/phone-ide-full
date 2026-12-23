Scan the cells in any fixed order.
The first time the scan lands on a land cell that has not been visited, that cell belongs to an island nobody has counted yet, so add one.

Then, before the scan moves on, flood out from that cell: visit its four neighbors, their neighbors, and so on, marking every land cell reached.
The flood is what makes the count right.
Without it the next cell of the same island would look new and be counted again.

The mark can be a separate set of visited cells, or the cell itself turned to water when the caller does not need the grid back.
Mark a cell when you add it to the pending pile, not when you take it off, or the same cell is added once per neighbor.

A 200 by 200 grid of land is one island of 40,000 cells.
A flood that calls itself once per cell goes tens of thousands of calls deep there, which is more than a call stack allows.
Keeping the pending cells in your own stack or queue has no such limit, and the order they come out does not matter for counting.

Every cell is scanned once and flooded at most once: O(rows x cols) time and space.

Rule of thumb: "how many groups" is count-and-flood, one count per unvisited start, one flood to make sure it stays one.
