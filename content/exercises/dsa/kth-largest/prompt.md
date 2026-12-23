Given a list of integers `nums` and an integer `k`, return the kth largest value.

That is the value at position `k` when the list is sorted from largest to smallest, so duplicates each take a place.
`k` is at least 1 and at most the length of the list.

```text
Input:  nums = [3, 2, 1, 5, 6, 4], k = 2
Output: 5

Input:  nums = [3, 2, 3, 1, 2, 4, 5, 5, 6], k = 4
Output: 4

Input:  nums = [7, 7, 7], k = 2
Output: 7
```

The list may be long while `k` stays small, so aim to do better than sorting all of it.

JavaScript has no built-in heap, so the TypeScript and JavaScript stubs come with a small, finished heap class to use.
It is built with a comparison function that takes two items and returns true when the first should come out before the second.
