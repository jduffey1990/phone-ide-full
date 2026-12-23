Given the root of a binary search tree and two of its nodes, `p` and `q`, return their lowest common ancestor: the deepest node that has both of them in its subtree.
A node counts as being in its own subtree.

The tree's values are all different, and `p` and `q` are always in the tree.

Trees are shown below in level order, with null meaning no child.
The tests build real nodes from that form and pass you the root.
The tests look `p` and `q` up by value and pass you the nodes, and they expect a node back.
The output below shows the value of that node.

```text
Input:  [6, 2, 8, 0, 4, 7, 9, null, null, 3, 5], p = 2, q = 8
Output: 6

Input:  [6, 2, 8, 0, 4, 7, 9, null, null, 3, 5], p = 2, q = 4
Output: 2

Input:  [6, 2, 8, 0, 4, 7, 9, null, null, 3, 5], p = 3, q = 5
Output: 4
```
