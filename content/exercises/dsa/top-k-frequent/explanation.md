The question has two parts that do not touch each other.
First count: one pass over the list builds a map from each value to how many times it appears.
After that the original list is no longer needed, and the problem has become "pick the k entries with the largest count", which is "Kth largest element" over pairs instead of plain numbers.

Counting has to be that single pass.
Asking "how many times does this value appear" once per distinct value rescans the list every time, and with 50,000 different values that is billions of steps.

For the picking there are three reasonable choices.
Sort the distinct values by count and take the first k: simple, O(m log m) for m distinct values.
Keep a heap capped at k and evict the least frequent on overflow: O(m log k), which is better when k is small.
Or use the fact that no count can exceed n: make n + 1 buckets, drop each value into the bucket for its count, and read buckets from the top until you have k, which is O(n) with no comparison at all.

Rule of thumb: when the ranking is by a derived number, compute that number for everything first, then rank.
