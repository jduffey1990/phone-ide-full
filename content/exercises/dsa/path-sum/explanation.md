Instead of adding values up on the way down and comparing at the bottom, hand each child what is still owed: the target minus the node's own value.
Each call then faces the same question on a smaller tree with a smaller target, and no running total has to be carried or undone.

The question is settled only at a leaf: the path counts when the leaf's value is exactly what is still owed.
Where you place that check is the whole exercise.
Checking "owed is 0" at an empty child instead says yes for a node with one child, because its missing side looks like the end of a path.
`[1, 2]` with target 1 is the case: the 1 is not a leaf.

For the same reason an empty tree is false even for a target of 0.
It has no leaf, so it has no path.

Values can be negative, so being over the target proves nothing and no branch can be cut early.

O(n) time in the worst case, and the search stops at the first path that works.

Rule of thumb: pass down what remains, and decide at the node that defines the end, here a leaf.
