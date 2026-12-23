Order is the one thing an anagram ignores, so compare something that has no order: how many times each character appears.
Build a map from character to count for each string and the two strings are anagrams exactly when the maps are equal.

Counts are what matter, not just which characters are present.
`aacc` and `ccac` use the same two letters, but one has two of each and the other has three c's and one a.
A set of letters would call them equal; a count map does not.

Different lengths can never match, so checking that first skips the counting entirely.

Sorting both strings and comparing also works, at O(n log n).
Counting is O(n) time, and the extra space is bounded by the size of the alphabet.

Rule of thumb: "same items, any order" means compare counts.
