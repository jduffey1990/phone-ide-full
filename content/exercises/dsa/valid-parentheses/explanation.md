The bracket that must close next is always the one that opened last.
That is last in, first out, which is what a stack gives you.

Walk the string once.
Push every opener.
On a closer, the top of the stack has to be its matching opener: pop it and compare.
A table from each closer to its opener turns that comparison into one lookup.

Three things make a string invalid, and each needs its own check.
The popped opener is the wrong kind, as in `(]`.
There is nothing to pop, as in `)`.
The walk ends with openers still on the stack, as in `(()`.
The last one is the easy one to forget: "never mismatched" is not the same as "valid".

Counting brackets is not enough, because `([)]` has the right counts in the wrong order.

Each character is pushed or popped once: O(n) time, and O(n) space when the string is all openers.
Rule of thumb: when the newest unfinished thing must be finished first, reach for a stack.
