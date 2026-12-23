A network of n nodes labelled 1 to n was a tree, and then one extra edge was added.
`edges` lists all n edges as pairs of labels, in the order they were added.

Return the edge that, read in that order, first joins two nodes that were already connected.
Return it as the same pair it appears as in `edges`.

```text
Input:  [[1, 2], [1, 3], [2, 3]]
Output: [2, 3]

Input:  [[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]
Output: [1, 4]
```

Networks can have thousands of nodes in one long chain.
