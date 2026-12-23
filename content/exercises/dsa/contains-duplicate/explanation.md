Comparing every pair asks the same question over and over: "have I seen this value before?".
A set answers that in constant time, because it hashes the value straight to the slot where it would live.

Walk the list once.
If the current value is already in the set, that is the duplicate and you can stop right there.
Otherwise add it and move on.

Stopping at the first repeat is why this beats building the whole set and comparing sizes when a duplicate sits near the front, though both are O(n) time and O(n) extra space.

Rule of thumb: when the question is "seen before?", reach for a set.
