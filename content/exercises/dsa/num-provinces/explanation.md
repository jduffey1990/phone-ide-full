This is counting islands with the grid taken away.
The skeleton is the same: go through the cities in order, and each city that has not been visited starts a new province, so add one and then visit everything reachable from it before moving on.

Two things change.

The neighbors of a cell on a grid are the four cells around it.
The neighbors of city i are every j with a 1 in row i, so finding them is a loop across the row.
Cities 0 and 3 can be neighbors while 1 and 2 sit between them in the numbering: position in the matrix says nothing about closeness.

The visited mark also has to move.
On a grid you can overwrite the cell.
Here a cell of the matrix is a connection, not a city, so keep a separate visited set (or one flag per city).

"Through other cities" is what the search handles: 0 connects to 1 and 1 connects to 2, so the search from 0 reaches 2 on its second step even though row 0 has a 0 in column 2.
Counting rows that look different, or counting 1s, misses that.

Each city is visited once and each visit reads one row: O(n^2) time, which is the size of the input.

Rule of thumb: a grid is a graph whose neighbor rule is "four offsets"; swap the neighbor rule and the visited mark, and every grid traversal carries over.
