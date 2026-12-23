Given two strings `s` and `t`, return the shortest substring of `s` that contains every character of `t`.

A character that appears twice in `t` must appear at least twice in the substring.
The characters may come in any order, with other characters in between, and upper and lower case are different characters.
Return an empty string when no substring works.

`t` has at least one character, and the tests never have two shortest answers of the same length.

```text
Input:  s = "ADOBECODEBANC", t = "ABC"
Output: "BANC"

Input:  s = "aabbcc", t = "abc"
Output: "abbc"

Input:  s = "a", t = "aa"
Output: ""
```

`s` can hold 40,000 characters, so aim for one pass over it.
