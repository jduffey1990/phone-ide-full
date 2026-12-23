A trie is a tree where each edge is a letter and each path from the root spells a prefix.
"car", "care" and "cart" share the nodes for c, a, r and only branch after that.

A lookup has two phases.
First walk down one child per letter of the prefix: O(prefix length), however many words are stored.
If a step is missing, no word has that prefix.
Then collect: everything below that node starts with the prefix, so a depth-first walk that carries the letters so far visits only the matching words.

The end-of-word mark is what makes it a word store and not just a prefix store.
After adding only "cart", the path c, a, r exists, but "car" was never added; without the mark, "car" would be reported.
After adding both, "car" ends at a node that also has a child, so "is this a leaf?" cannot be the test either.
Setting the mark twice changes nothing, which is why a repeated word is stored once.

A sorted list with a binary search answers the same query in O(log n + k) and is often good enough; the trie wins when prefixes are long, words share a lot, or you need per-letter steps (autocomplete as you type).

Rule of thumb: tries for "everything starting with", with an explicit end marker on each node that ends a word.
