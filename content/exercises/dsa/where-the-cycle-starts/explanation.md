Phase one: a slow pointer moves one node per step, a fast one two.
If the list ends, the fast pointer falls off it.
If there is a cycle, both end up inside it, and the gap between them shrinks by one every step, so the fast one catches the slow one within one lap.

Phase two is the arithmetic.
Say the cycle starts `a` steps from the head, they meet `b` steps into the cycle, and the cycle is `c` long.
The slow pointer walked `a + b`; the fast one walked twice that, and the extra `a + b` is a whole number of laps.
So `a + b` is a multiple of `c`, which means walking `a` more steps from the meeting point lands exactly on the cycle start.
A second pointer from the head also reaches the start after `a` steps, so moving both one step at a time, they meet there.

Pointers are compared by identity, the same node object, never by value: two different nodes can hold the same value.

O(n) time, O(1) memory: two or three references, whatever the length.
A set of visited nodes is simpler and also O(n) time, but its memory grows with the list.

Rule of thumb: two pointers at different speeds detect cycles; resetting one to the start finds where it begins.
