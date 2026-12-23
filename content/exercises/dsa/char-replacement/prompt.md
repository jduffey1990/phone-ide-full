`s` is a string of uppercase letters, and you may replace at most `k` of them, each with any uppercase letter.
Return the length of the longest substring that can be made of one repeated letter.

A substring is a contiguous piece of the string.
The string may be empty, and `k` may be 0 or larger than the string.

```text
Input:  s = "AABABBA", k = 1
Output: 4

Input:  s = "ABAB", k = 2
Output: 4

Input:  s = "ABCDE", k = 1
Output: 2
```

In the first example, replacing the B in "AABA" gives "AAAA".

The string can hold 40,000 letters, so aim for one pass.
