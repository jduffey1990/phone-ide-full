`"read" in "readwrite admin"` asks whether the characters appear in a row anywhere, so it is `True`.
`granted.split()` cuts on whitespace into whole tokens, and `in` on a set hashes the probe and checks for an equal element, which is an exact match.

`<=` on sets is the subset test: every element on the left is on the right.
The empty set is a subset of everything, so nothing required means access.

Rule of thumb: tokenize before you test membership in delimited text.
