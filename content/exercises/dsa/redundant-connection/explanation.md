Union-find keeps one parent pointer per node.
Following parents from any node ends at the root that names its group, and a node that is its own parent is a root.
"Are a and b already connected?" becomes "do they reach the same root?", with no search of the graph, and joining two groups is one assignment: point one root at the other.

Process the edges in order.
An edge whose ends have different roots joins two separate groups, which is what every edge of a tree does.
The first edge whose ends already share a root adds a second route between them, so it closes the cycle and is the answer.

Sharing a root is a stronger test than "both ends have appeared before".
Two nodes can each sit in a group of their own, both already seen, and an edge between them is a perfectly good tree edge.

Left alone, the parent pointers can form a long chain, and every lookup walks all of it.
Path compression fixes that: after finding the root, point every node on the walked path straight at it, so the next lookup from any of them is one step.
With compression (and joining the smaller group under the larger, if you add it) each operation is effectively constant, and the whole pass is close to O(n).

Rule of thumb: "are these connected yet?" asked while edges arrive is union-find; "find a path" on a finished graph is a breadth-first or depth-first search.
