Labels run 1 to n and there are n edges, so a parent array of `edges.length + 1` slots covers every label, with slot 0 unused.
Fill it so that each slot holds its own index: every node starts as its own root.
