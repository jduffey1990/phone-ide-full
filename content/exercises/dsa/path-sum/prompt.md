Given the root of a binary tree and an integer target, return whether some path from the root down to a leaf has values that add up to exactly the target.

A leaf is a node with no children.
The path must start at the root and end at a leaf.
Values may be negative.

Trees are shown below in level order, with null meaning no child.
The tests build real nodes from that form and pass you the root.

```text
Input:  [5, 4, 8, 11, null, 13, 4, 7, 2, null, null, null, 1], target = 22
Output: true

Input:  [5, 4, 8, 11, null, 13, 4, 7, 2, null, null, null, 1], target = 9
Output: false

Input:  [], target = 0
Output: false
```

In the first example the path is 5, 4, 11, 2.
In the second, 5 + 4 is 9, but the 4 has a child, so the path does not end there.
