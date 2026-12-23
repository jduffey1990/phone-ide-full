You never have to build the tree.
Each of the three rules is a count over the edge list, and each count needs only one of the two columns.

Read the edges into a column of children and a column of parents.
A child with two parents is a repeat in the child column.
A parent with three children is a label that appears three times in the parent column.
The roots are the labels that appear as a parent and never as a child, which is a set difference, and there must be exactly one.

The rules are independent, so each needs its own check.
`(1,2), (1,3), (2,3)` has a single root and no crowded parent, and still fails because 1 has two parents.
`(1,2), (3,4)` passes both counting rules and fails on having two roots.

Parse by the comma, not by position: `(12,3)` has a two-character label.
Labels can stay as text, since they are only ever compared for equality.

What these checks cannot see is a loop that hangs off a real tree, which is why the prompt rules loops out.
Catching one needs a walk from the root that counts the nodes it reaches.

One pass, O(n) time and space.

Rule of thumb: before building a structure to validate it, ask whether its rules are just counts.
