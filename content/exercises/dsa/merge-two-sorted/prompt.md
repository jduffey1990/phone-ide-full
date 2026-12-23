Given the heads of two sorted singly linked lists, `a` and `b`, merge them into one sorted list and return its head.

Lists are shown below as the values from head to tail.
The tests build real nodes from that form and pass you the heads, and an empty list is no node at all.

Reuse the existing nodes: the result is made of the nodes of `a` and `b`, with no new ones.
When values tie, the node from `a` comes first.

```text
Input:  a = [1, 3, 5], b = [2, 3, 4]
Output: [1, 2, 3, 3, 4, 5]

Input:  a = [], b = [1, 2]
Output: [1, 2]

Input:  a = [], b = []
Output: []
```
