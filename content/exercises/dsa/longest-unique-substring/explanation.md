Keep a window that never contains a repeat, and grow it one character at a time on the right.
The only time it has to change on the left is when the new character is already inside it.
Then the window must start just after the earlier copy, because every start at or before that copy still holds both.

A map from character to the last index where it appeared makes that a jump instead of a crawl.
When the new character has an earlier index, move the left edge to one past it, then record the new index and measure the window.

The jump needs a guard: only move when the earlier index is at or after the left edge.
The map remembers characters the window has already left behind.
In `"abba"`, the second `b` moves the left edge to index 2.
The final `a` was last seen at index 0, which is outside the window, and jumping to index 1 would drag the left edge backwards and count `"bba"` as length 3.

The edge moves to just past the repeat, not all the way to the current character.
In `"dvdf"` the second `d` restarts the window at `v`, which gives `"vdf"`.

Each character is visited once: O(n) time, and the map holds at most one entry per distinct character.

Rule of thumb: a window's left edge only ever moves forward, so guard any jump against going back.
