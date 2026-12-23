A node holds two references, one per child.
Mirroring a node is exchanging those two references: nothing is copied and no value moves, the whole left subtree simply hangs on the other side now.

One exchange at the root is not enough, because the subtree that moved is still laid out the old way inside.
So the same exchange has to happen at every node.
The order does not matter: swap then descend, or descend then swap, both touch each node exactly once.

A lone child is the case to check.
Exchanging "a node" with "nothing" is still an exchange, and it is what moves an only child to the other side.

O(n) time, and memory equal to the height of the tree for the recursion.

Rule of thumb: do the local job for one node, then hand each child the same job.
