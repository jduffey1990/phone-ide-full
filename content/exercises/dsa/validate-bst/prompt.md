Given the root of a binary tree, return whether it is a valid binary search tree.

In a valid one, every value in a node's left subtree is strictly less than the node's value, every value in its right subtree is strictly greater, and both subtrees are valid themselves.
An empty tree is valid.

Trees are shown below in level order, with null meaning no child.
The tests build real nodes from that form and pass you the root.

```text
Input:  [2, 1, 3]
Output: true

Input:  [5, 4, 6, null, null, 3, 7]
Output: false

Input:  [2, 2]
Output: false
```

In the second example 3 is a fine left child for 6, but it sits to the right of 5.
