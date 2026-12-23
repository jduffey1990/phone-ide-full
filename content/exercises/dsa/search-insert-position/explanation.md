A plain binary search throws its work away on a miss and reports "not found".
But the search has not learned nothing: by the time the range is empty, it has narrowed down exactly where the target belongs.

Think about what each move of the low end means.
`lo` only ever moves to `mid + 1`, and only when the element at `mid` is smaller than the target.
So everything to the left of `lo` is smaller than the target, always.
The high end only moves down onto or past elements that are not smaller.
When the two meet, `lo` sits on the first element that is not smaller than the target.

If the target is in the list, that element is the target.
If it is not, that element is the one the target must go in front of.
Either way the answer is `lo`, so there is no separate "found" case to write.

The insert position can be one past the last element, when the target is bigger than everything.
Starting the high end at the length of the list, as an exclusive bound, makes that position reachable; with it, the loop runs while `lo < hi` and the high end moves to `mid`, not `mid - 1`.

Still O(log n): a miss costs the same handful of looks as a hit.
Rule of thumb: ask what is true of everything left of `lo`, and the place the loop ends tells you more than "not found".
