Given an unsorted list of integers `nums`, return the length of the longest run of consecutive integers that can be formed from its values.

The values of a run do not have to sit next to each other in the list, and a repeated value counts once.

```text
Input:  [100, 4, 200, 1, 3, 2]
Output: 4

Input:  [1, 2, 0, 1]
Output: 3

Input:  []
Output: 0
```

In the first example the run is 1, 2, 3, 4.
The list can hold 50,000 numbers that form one long run, so the work per number has to stay small.
