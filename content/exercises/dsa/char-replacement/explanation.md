Take any window and ask what it costs to make it one repeated letter.
The cheapest plan keeps the letter that already appears most and replaces all the others.
So the cost is the window length minus the count of its most common letter, and the window is usable when that cost is at most `k`.

That gives a sliding window with letter counts.
Grow the right edge one letter at a time and add the letter to the counts.
When the cost goes above `k`, move the left edge one step and take that letter out of the counts.
The answer is the widest window seen.

The letter to keep is the most common one in the window, which is not always the first.
In `"ABBB"` with one replacement, the window keeps B and replaces the leading A.

One detail makes the loop simple: the highest count never has to be lowered when the left edge moves.
A stale, too-high value only lets the window keep its current width, never grow.
The window grows only when some letter's count beats the old record, and at that moment the record is true for the current window.
So the window slides at its best width until a better one appears, and one step of the left edge per letter is enough: no inner loop.

Each letter enters and leaves once: O(n) time, and the counts hold at most 26 entries.

Rule of thumb: for "longest window with at most k bad items", define bad as window size minus the part you keep, and let the window only ever grow or slide.
