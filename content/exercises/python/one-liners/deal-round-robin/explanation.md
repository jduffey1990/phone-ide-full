`cards[i::players]` starts at index `i` and takes every `players`th element after it, building a new list.
Hand 0 gets indexes 0, 3, 6, hand 1 gets 1, 4, and so on, which is the same set a dealer hands out one at a time.
A start past the end gives an empty list, not an error, so extra players come out as empty hands.

Rule of thumb: when the pattern is "every nth from an offset", the slice step says it directly.
