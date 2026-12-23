Walk the string keeping track of where the current run started.
A run's length is not known until it is over, and the only signal that it is over is meeting a character that differs from the run's own.
At that moment, write the run's character and its length, and start a new run at the current position.

That signal never comes for the last run, because nothing follows it.
A loop that only writes on a change of character turns `"aaaab"` into `"a4"` and silently drops the `b`.
There are two ways to close it: write once more after the loop, or let the loop run one position past the end and treat "past the end" as a change of character.

Collect the pieces in a list and join them once at the end.
Adding to a string inside the loop copies everything built so far on each step, which can turn a single pass into quadratic work on a long input.

The comparison at the end is on length, and it is strict: `"aabb"` compresses to `"a2b2"`, which is the same length, so the original comes back.

One pass, O(n) time and O(n) extra space.

Rule of thumb: whenever work is triggered by "the next item is different", ask what triggers it for the last group.
