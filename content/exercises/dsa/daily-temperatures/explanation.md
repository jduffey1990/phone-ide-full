The slow way scans forward from every day to its next warmer one, and re-reads the same stretch of days again and again.

Instead, keep a stack of the indices of days that have not found a warmer day yet.
Their temperatures fall from the bottom of the stack to the top, because any day that was colder than a later one has already been popped.
When a new day arrives, every day on top of the stack that is colder has just found its answer: pop it, and its wait is the gap between the two indices.
Then push the new day.

Store indices, not temperatures: the answer is a distance, and the temperature can be looked up from the index.
Days left on the stack at the end never got warmer and keep their 0.

Each index is pushed once and popped at most once, so the whole thing is O(n).
