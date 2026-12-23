Fill positions left to right.
At each depth, any item not already on the path can go next, so the tree has n choices at the top, n - 1 below, and so on: n factorial leaves.

A list of flags, one per item, answers "is item i taken?" in O(1).
Searching the path for the item instead works for distinct items but costs O(n) per check.
Both the path and the flags are changed going down and restored coming back up, so siblings see the same state their parent saw.

The leaf records a copy of the path, for the same reason as in subsets: the one path list is reused for every ordering.

O(n * n!) time, O(n) extra space besides the output.
With repeated items, sort first and skip an item equal to the previous one when that previous one is unused, or you emit duplicates.

Rule of thumb: permutations need "what is used", subsets need "where am I", combinations need "where may I start".
