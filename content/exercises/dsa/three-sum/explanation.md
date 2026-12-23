Fix one number and the problem shrinks: find two others that add up to its negative.
That is a pair-sum search, and on sorted input a pair-sum search is two pointers moving inward.

So sort the list once.
Then for each position i, put a left pointer just after i and a right pointer at the end.
If the three add up to less than 0, move left forward to raise the sum; more than 0, move right back to lower it; exactly 0, record the triplet and move both.
Searching only to the right of i means each triplet is found with its smallest number as the fixed one, never again from another angle.

Repeated values are the remaining source of duplicate triplets, and sorting has put them side by side.
Skip an i whose value equals the one before it, and after recording a triplet step left and right past any copies of the values just used.
Collecting the triplets into a set gives the same result at the cost of the extra storage.

Sorting is O(n log n) and the search is one two-pointer pass per fixed number, O(n^2) overall, against O(n^3) for trying every triple.

Rule of thumb: reduce a k-sum to a (k-1)-sum by fixing one element, and let sorting both drive the pointers and line up the duplicates.
