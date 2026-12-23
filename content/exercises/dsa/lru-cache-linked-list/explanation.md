Two structures share the same nodes.
A map from key to node finds an entry in O(1).
A doubly linked list holds those nodes in order of last use, least recent at one end and most recent at the other.

Because each node knows both neighbors, taking it out of the list is two pointer writes: its previous node points past it, and its next node points back past it.
Putting it at the recent end is four more.
Nothing is searched or shifted, which is what a plain list cannot offer: finding and removing an item from the middle of one is O(n).

Two sentinel nodes, a head and a tail that hold no entry, sit permanently at the ends.
The list is then never empty and every real node always has two neighbors, so unlinking and linking need no "is this the first or last node?" branches.

A hit or an update unlinks the node and relinks it next to the tail.
A new key at full capacity first removes the node after the head, and that node must carry its own key so the map entry can be deleted too.

Rule of thumb: when you need O(1) lookup and O(1) reordering together, keep a map whose values are the nodes of a doubly linked list.
