The built-in map already remembers the order its keys were inserted in.
Setting a new key puts it at the end; setting a key that already exists replaces the value where it sits and keeps the old position; deleting unlinks it.
All three are O(1).

So "use" is delete, then set: the key moves to the end, and the order of the map becomes the order of last use.
The least recently used key is always the first one, and reading the first key walks nothing.

`get` has to test whether the key is present, not whether the value looks truthy.
A cached 0 or empty string is still an entry, and a truthiness check would skip the refresh (or report a miss) for it.

Without an ordered map this takes a hash map plus a hand-written doubly linked list.
The ordered map already is that pair.

Rule of thumb: an ordered map is a recency list for free; delete-then-set moves a key to the end.
