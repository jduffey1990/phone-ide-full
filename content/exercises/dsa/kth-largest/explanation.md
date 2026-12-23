Sorting everything answers the question, but it orders all n values to read one of them.
The kth largest only needs the k largest values, and of those only the smallest.

So keep a group of at most k values and let every number try to join.
Whenever the group grows to k + 1, throw out its smallest member.
A value is thrown out only when k others are at least as large, so it could never have been the answer.
After the last number the group holds the k largest, and the smallest of them is the kth largest.

The operation the group needs is "remove the smallest, quickly", and that is what a min-heap does: its smallest item sits on top, and pushing or popping costs O(log k) when the heap holds k items.
It feels backwards, a min-heap to find something large, but the heap's top is the member you want to evict, not the one you want to keep.

O(n log k) time and O(k) space, against O(n log n) for a full sort.
It also works on a stream, since it never needs the whole input at once.

Rule of thumb: to keep the k largest, hold a min-heap of size k; the top is both the next to go and, at the end, the answer.
