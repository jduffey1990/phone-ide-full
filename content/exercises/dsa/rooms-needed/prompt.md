Each meeting is a `[start, end]` pair.
Return the fewest rooms so that no two meetings that overlap share a room.

A meeting ending at 10 frees its room for one starting at 10.
The meetings are in no particular order.

```text
Input:  [[0, 30], [5, 10], [15, 20]]
Output: 2

Input:  [[1, 5], [5, 10], [10, 15]]
Output: 1

Input:  []
Output: 0
```
