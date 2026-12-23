Walk the meetings in the order they begin, and keep the end time of every room currently in use.
The only room worth asking about is the one that ends earliest: if that one is not free by this meeting's start, none is.

So each meeting does one of two things.
If the earliest end is at or before its start (at, because back-to-back is fine), it takes over that room: that end time is replaced by its own.
Otherwise every room is busy, and it opens a new one.
The collection of end times only grows at a moment when all rooms are busy at once, so its final size is the peak overlap, which is the answer.

What you need from the collection is "smallest end, fast", which is a min-heap: O(log n) per meeting, O(n log n) overall with the sort.

There is an equivalent without a heap.
Sort the starts and the ends separately, and sweep the starts with a pointer into the ends.
A start that is at or after the current end reuses a room, so the end pointer moves on; any other start needs a new room.
It works because the count only depends on how many meetings have ended by each start, not on which meeting had which room.

Rule of thumb: "how many at once" over intervals is a sweep in start order against the earliest end.
