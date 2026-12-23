You are given an N by N matrix of 0s and 1s (N is 2 to 5) as a list of strings, one string per row, such as `"(1,0,0)"`.
A 1 in row X, column Y is a connection from node X to node Y.
Connections are one-way: X to Y says nothing about Y to X.

The matrix is transitive when every pair of connections X to Y and Y to Z comes with the connection X to Z.

- If the matrix is transitive, return the string `"transitive"`.
- Otherwise return every connection that must be added to make it transitive, written as `"(X,Y)"` and joined with `-`, sorted by first node and then by second node.

Adding a connection can create a new pair that needs another one, so keep going until nothing is missing.
Ignore a node's connection to itself: never report `(X,X)`.

```text
Input:  ["(1,1,1)", "(1,0,0)", "(0,1,0)"]
Output: "(1,2)-(2,0)"

Input:  ["(1,1,1)", "(0,1,1)", "(0,0,1)"]
Output: "transitive"

Input:  ["(0,1,0,0)", "(0,0,1,0)", "(0,0,0,1)", "(0,0,0,0)"]
Output: "(0,2)-(0,3)-(1,3)"
```
