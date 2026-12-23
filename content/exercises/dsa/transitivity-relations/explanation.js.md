Copy the matrix with `matrix.map((row) => [...row])`.
`[...matrix]` copies only the outer array, so marking a new connection in the copy would write through to the input rows and the comparison at the end would find nothing missing.

To read a row, `row.slice(1, -1)` drops the parentheses from `"(1,0,1)"`, and splitting the rest on the comma gives the three cells.
