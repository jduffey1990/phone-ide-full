In a search tree a value tells you which side it is on.
Stand at the root and compare it with both targets.
If both are smaller, they are both in the left subtree, and so is everything they have in common below here: step left.
If both are larger, step right.

The first node where that stops being true is the answer.
Either the two targets fall on different sides, so no node further down can contain both, or the node you are standing on is one of them, and a node counts as its own ancestor.
One test covers both: "not both smaller and not both larger".

Nothing is searched.
The walk follows a single path from the root, so it costs the height of the tree, not its size, and needs no memory when written as a loop.

In a plain binary tree, with no ordering to steer by, the same question needs a full traversal that reports upward where each target was found.

Rule of thumb: in a search tree, let the comparison pick the one direction worth going.
