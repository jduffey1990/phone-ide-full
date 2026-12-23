The rule is about subtrees, not about parent and child.
A node deep on the right side of the root must be greater than the root, however many turns the path took on the way down.
Comparing each node only with its own parent accepts `[5, 4, 6, null, null, 3, 7]`: 3 is less than 6, and nobody asks about the 5.

So each node lives inside an open range inherited from its ancestors.
The root may be anything.
Going left tightens the upper end to the parent's value, going right tightens the lower end, and the other end is passed down unchanged.
A node outside its range makes the tree invalid, and that includes a node equal to either end, because the comparison is strict.

Start the range unbounded on both sides.
"No bound yet" has to stay distinct from a bound of 0, or a tree with 0 at the root stops checking one side.

An inorder walk gives the same answer from the other direction: a tree is a search tree exactly when its inorder values strictly increase.

O(n) time, one visit per node.

Rule of thumb: when a constraint comes from every ancestor, carry it down as a parameter instead of looking back up.
