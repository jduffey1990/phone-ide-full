A tree's depth is defined by its subtrees: an empty tree is 0 deep, and any other tree is one node (the root) on top of whichever child subtree is deeper.
That definition is already the algorithm.
Each call answers for its own subtree, so nothing has to be shared between branches: the left answer and the right answer come back as plain numbers and the node keeps the larger one, plus one for itself.

The same number falls out of walking the tree a level at a time and counting levels, since the last level you reach is the deepest one.

It is the larger branch, not the sum: a path goes down one side only.

Every node is visited once, O(n) time.
The recursion holds one frame per node on the current path, so its memory is the height of the tree.

Rule of thumb: when a tree question can be answered for a node from its children's answers alone, write the base case for the empty tree and combine.
