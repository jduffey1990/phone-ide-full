Reading one element past the end of a list is an error or a hole, but asking for a range is different.
A range request clamps its end to the length of the list, so "the first five" of a three item list is simply those three, and of an empty list is an empty list.
That makes the short album and the empty album the same code path as the full one, with no branch on the length.

The two halves of the answer come from different places.
The count is the length of the whole response, taken before anything is cut.
The titles come from the cut copy.
Counting after the cut would report 5 for every large album.

Rule of thumb: take a range instead of indexing in a loop, and let the clamp handle the short case.
