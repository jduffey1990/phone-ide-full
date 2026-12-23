The textbook binary search returns the moment the middle item equals the target.
With repeats in the list, that hands back whichever equal item the midpoints happened to land on, which is rarely the first.

Lower bound drops the "found it" branch and asks a yes-or-no question instead: is the middle item less than the target?
The search keeps one promise the whole way: everything before `lo` is less than the target, and everything from `hi` on is not.
It starts true with nothing on either side (`lo` at 0, `hi` at the length).
If the middle item is less than the target, the boundary is to its right, so `lo` becomes `mid + 1`.
Otherwise the middle item might itself be the first one that is not less, so `hi` becomes `mid`, keeping it in play.
An equal item takes that second branch, so the search keeps moving left through a run of equals until there is nothing equal before it.

When `lo` meets `hi`, the promise pins that index as the boundary.
It is the first equal item if there is one, the place the target would be inserted if there is not, and the length of the list if everything is smaller.
There is always an answer, so there is no "not found" value.

Going through `compare` instead of `<` lets the same loop search dates, strings or records, and it is the only place the items are examined.

About log2(n) comparisons: 11 at most for 1,000 items.
Rule of thumb: write binary search as "find the first index where a condition turns true"; exact match, insert position and upper bound are the same loop with a different condition.
