Whether a character is unique depends on the whole string, including the part after it.
So no single left-to-right pass can decide on the spot: at index 0 of `abca` the a looks unique until the very end.

Split the work into two passes.
The first pass counts every character.
The second pass walks the string again from the left and returns the first index whose character has a count of exactly 1.

Walking the string in order on the second pass is what makes the answer the first one.
Walking the counts instead only works if the map happens to remember insertion order.

Two passes over n characters is O(n) time, and the map holds at most one entry per distinct character.

Rule of thumb: when the answer for an item depends on items that come later, gather the facts in one pass and decide in a second.
