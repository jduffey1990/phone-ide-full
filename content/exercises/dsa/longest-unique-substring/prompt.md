Given a string `s`, return the length of the longest substring in which no character appears twice.

A substring is a contiguous piece of the string.
Every character counts, including spaces and symbols, and the string may be empty.

```text
Input:  s = "abcabcbb"
Output: 3

Input:  s = "bbbbb"
Output: 1

Input:  s = "pwwkew"
Output: 3
```

The last answer is "wke".
"pwke" has no repeats either, but its letters are not next to each other in `s`.

The string can hold 50,000 characters, so aim for one pass.
