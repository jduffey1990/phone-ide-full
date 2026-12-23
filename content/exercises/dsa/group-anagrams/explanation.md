Comparing every word with every other word is quadratic.
The way out is to give each word a label that all of its anagrams share and nothing else does, a canonical key.
Then grouping is one pass: compute the key, drop the word into that key's bucket in a map.

The simplest key is the word's own letters in sorted order: `eat`, `tea` and `ate` all become `aet`.
A count of each of the 26 letters works too and avoids the sort.
The key has to carry counts, not just which letters appear, or `aab` and `abb` would share a bucket.

The key must also be something a map can hash by value, such as a string.

With n words of length k this is O(n * k log k) using sorted keys, O(n * k) using counts.

Rule of thumb: to group things that are "the same up to X", map each one to a form where X no longer shows, then bucket by it.
