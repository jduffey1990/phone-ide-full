Given a string `s` of letters, replace each run of the same character with that character followed by the length of the run.
A character that appears once in a row still gets its count, so `"b"` becomes `"b1"`.
Upper and lower case are different characters.

If the result is not strictly shorter than `s`, return `s` unchanged.

```text
Input:  s = "aabcccccaaa"
Output: "a2b1c5a3"

Input:  s = "abc"
Output: "abc"

Input:  s = "aabb"
Output: "aabb"
```

`s` can be 100,000 characters long.
