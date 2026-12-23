Python's default recursion limit is 1000 frames, so a recursive answer fails on a tree that is one chain longer than that.
When the input can be that lopsided, count levels with a queue instead of raising the limit.
