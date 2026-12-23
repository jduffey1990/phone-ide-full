Answering each query with its own scan of the second list repeats the same work: the next greater value of 1 in `[1, 3, 4, 2]` does not depend on who is asking.
So answer the question once for every value in the second list, then look the queries up.

Walk the second list with a stack of values that have not met anything greater yet.
Those values fall from the bottom of the stack to the top, because a value smaller than a later one would already have been popped.
When a new value arrives, every smaller value on top of the stack has just found its answer: pop each one and record "popped value maps to new value".
Then push the new value.
Whatever is still on the stack at the end has nothing greater to its right, so it never gets an entry.

The values are all different, so the value itself works as the key.
Each query is then one lookup, with -1 for a missing entry.

Every value is pushed once and popped at most once: O(n + m) time for lists of length n and m, against O(n * m) for a scan per query.
Rule of thumb: "the next thing greater than me" is a stack of things still waiting, settled by whoever arrives.
