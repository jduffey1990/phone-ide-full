A singly linked list may loop back on itself: its last node can point at an earlier node instead of ending.
Given the head, return the first node of the loop, or nothing (the language's null value) if the list ends.

Lists are shown below as the values from head to tail, plus the position the last node points back to.
The tests build real nodes and expect the node itself back, not its value or position.

```text
Input:  values = [1, 2, 3, 4], last node points back to position 1
Output: the node holding 2

Input:  values = [1, 2, 3], last node points back to position 0
Output: the node holding 1

Input:  values = [1, 2, 3], no loop
Output: null
```

Use a constant amount of extra memory: no collection of visited nodes, and no marks left on the nodes.
