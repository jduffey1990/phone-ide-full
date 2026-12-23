You are given a list `items`, a `target`, and a function `compare` that takes two items and returns a negative number when the first sorts before the second, zero when they are equal, and a positive number otherwise.
`items` is sorted by `compare` and may hold several items equal to `target`.

Return the first index whose item is not less than `target`.
If every item is less than `target`, return the length of the list.

```text
Input:  items = [1, 3, 3, 3, 7], target = 3   (compared as numbers)
Output: 1

Input:  items = [1, 3, 7], target = 4
Output: 2

Input:  items = [1, 3, 7], target = 9
Output: 3
```

Call `compare` about log2(n) times: the tests count the calls.
