Versions of a product are numbered 1 to `n`.
At some version a bug went in, and every version after a bad one is bad too.

You are given `n` and a function that takes a version number and returns whether that version is bad.
Return the number of the first bad version.

At least one version is bad, so version `n` always is.
Each check is slow, so make as few as you can: the tests count them, and they fail a check on any version outside 1 to `n`.

```text
Input:  n = 5, versions 4 and 5 are bad
Output: 4

Input:  n = 1, version 1 is bad
Output: 1
```
