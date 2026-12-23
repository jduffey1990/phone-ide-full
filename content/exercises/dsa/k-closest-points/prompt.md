Given a list of points, each a pair `[x, y]`, and an integer `k`, return the `k` points closest to the origin `[0, 0]`.

Closeness is straight-line distance.
Return the points in any order.
`k` is at least 1 and at most the number of points, and the tests never have a tie for the last place.

```text
Input:  points = [[1, 3], [-2, 2]], k = 1
Output: [[-2, 2]]

Input:  points = [[3, 3], [5, -1], [-2, 4]], k = 2
Output: [[3, 3], [-2, 4]]

Input:  points = [[0, 3], [2, 2]], k = 1
Output: [[2, 2]]
```

There may be many points while `k` stays small, so aim to do better than sorting all of them.

JavaScript has no built-in heap, so the TypeScript and JavaScript stubs come with a small, finished heap class to use.
It is built with a comparison function that takes two items and returns true when the first should come out before the second.
