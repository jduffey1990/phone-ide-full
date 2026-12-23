Given a string `s` and an integer `shift`, move every letter `shift` places along the alphabet and return the result.

Going past `z` wraps around to `a`.
A negative `shift` moves letters backward, and going back past `a` wraps around to `z`.
Upper case stays upper case and lower case stays lower case.
Only the 26 letters `A` to `Z` and `a` to `z` move: every other character is left as it is.

```text
Input:  s = "abc", shift = 1
Output: "bcd"

Input:  s = "Hello, World!", shift = 3
Output: "Khoor, Zruog!"

Input:  s = "abc", shift = -1
Output: "zab"
```

`shift` can be any integer from minus a billion to a billion, and `s` can be 100,000 characters long.
