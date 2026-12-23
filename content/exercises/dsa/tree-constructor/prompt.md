You are given a list of strings, each one an edge written as `"(child,parent)"`, with whole numbers as node labels.
Return whether the edges form a single binary tree.

They do when all three of these hold:

- every child has exactly one parent, so no label appears as a child twice
- no parent has more than two children
- there is exactly one root: a parent that is never a child

The list has at least one edge, and the edges never loop back on themselves.

```text
Input:  ["(1,2)", "(2,4)", "(5,7)", "(7,2)", "(9,5)"]
Output: true

Input:  ["(1,2)", "(3,2)", "(2,12)", "(5,2)"]
Output: false

Input:  ["(1,2)", "(1,3)"]
Output: false

Input:  ["(1,2)", "(3,4)"]
Output: false
```

The second has a parent with three children, the third a child with two parents, the fourth two roots.
