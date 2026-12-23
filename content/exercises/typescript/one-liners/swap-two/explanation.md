`[items[i], items[j]] = [items[j], items[i]]` runs in two phases.
First the right side is evaluated completely: a new two-element array holding the current values at `j` and `i`.
Then the left side is a pattern, and the values are written into `items[i]` and `items[j]` from that array.
Because the reads finished before the first write, nothing is overwritten too early.

The leading `;` is there because a line starting with `[` can be read as indexing into the previous line's expression when semicolons are omitted.

Rule of thumb: destructuring swaps are fine for readability; in a hot loop a plain temp variable avoids allocating that short-lived array.
