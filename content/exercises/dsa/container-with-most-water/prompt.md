You are given a list of non-negative integers `height`, where each value is the height of a vertical wall standing at that index.

Pick two walls.
Together with the floor they form a container that holds water up to the shorter wall, across the distance between their indices.
The walls in between do not get in the way.
Return the largest amount of water any pair of walls can hold.

```text
Input:  [1, 8, 6, 2, 5, 4, 8, 3, 7]
Output: 49

Input:  [1, 1]
Output: 1
```

In the first example the walls at indices 1 and 8 (heights 8 and 7) hold 7 * 7 = 49.
The list can hold 100,000 walls, so aim for better than trying every pair.
